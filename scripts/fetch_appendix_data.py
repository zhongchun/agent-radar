#!/usr/bin/env python3
"""Collect the appendix data for the daily report: Star-History trends + PostTrainBench.

Both sources are JS-rendered pages, so the report used to record "no data". There is
machine-readable data behind each of them:

  * Star-History: api.star-history.com/svg returns a chart whose polylines encode the
    real series. We parse the axis ticks (year / star labels) and the two path
    polylines, convert points to (date, stars), and validate the newest point against
    GitHub's authoritative stargazers_count.
  * PostTrainBench: posttrainbench.com/scores-v1.2.js is generated from their CSVs and
    exposes window.SCORES_DATA_V12 with aggregated scores per agent.

Output is Markdown tables meant to be pasted into the report appendix.

Usage:
  python3 scripts/fetch_appendix_data.py --repos langchain-ai/langchain,openai/openai-python
  python3 scripts/fetch_appendix_data.py --repos ... --json     # machine-readable

Exit codes: 0 ok, 1 both sources failed, 3 partial failure (one source worked).
"""

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path
from datetime import date, timedelta
from typing import Any, Dict, List, Optional, Tuple

UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/124 Safari/537.36"}
MONTHS = {
    "january": 1, "february": 2, "march": 3, "april": 4, "may": 5, "june": 6,
    "july": 7, "august": 8, "september": 9, "october": 10, "november": 11, "december": 12,
    "jan": 1, "feb": 2, "mar": 3, "apr": 4, "jun": 6, "jul": 7, "aug": 8,
    "sep": 9, "sept": 9, "oct": 10, "nov": 11, "dec": 12,
}
STAR_HISTORY = "https://api.star-history.com/svg?repos={repos}&type=Date"
PTB_SCORES = "https://posttrainbench.com/scores-v1.2.js"
GITHUB_REPO = "https://api.github.com/repos/{repo}"


CACHE_DIR = Path(__file__).resolve().parent.parent / ".cache"


def github_token() -> Optional[str]:
    """GITHUB_TOKEN from the environment, else from $HERMES_HOME/.env (5000 req/h vs 60)."""
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        return token
    env_file = Path(os.environ.get("HERMES_HOME", "~/.hermes")).expanduser() / ".env"
    try:
        for raw in env_file.read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            if line.startswith(("GITHUB_TOKEN=", "GH_TOKEN=")):
                return line.split("=", 1)[1].strip().strip('"').strip("'")
    except OSError:
        pass
    return None


def fetch(url: str, timeout: int = 40) -> str:
    headers = dict(UA)
    if url.startswith("https://api.github.com"):
        token = github_token()
        if token:
            headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return response.read().decode("utf-8", "replace")


def github_stars(repo: str, today: date) -> Optional[int]:
    """stargazers_count for a repo, cached per day (unauthenticated GitHub allows 60/h)."""
    cache_file = CACHE_DIR / f"github-stars-{today.isoformat()}.json"
    try:
        cached = json.loads(cache_file.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        cached = {}
    if repo in cached:
        return cached[repo]
    api = json.loads(fetch(GITHUB_REPO.format(repo=repo)))
    count = api.get("stargazers_count")
    cached[repo] = count
    try:
        CACHE_DIR.mkdir(exist_ok=True)
        cache_file.write_text(json.dumps(cached), encoding="utf-8")
    except OSError:
        pass
    return count


# --------------------------------------------------------------------------- SVG paths
NUMBER = re.compile(r"[-+]?(?:\d*\.\d+|\d+\.?)(?:[eE][-+]?\d+)?")
COMMAND = re.compile(r"[MmLlHhVvCcSsQqTtAaZz]")
# Numbers consumed per command (endpoint is what we care about, but all are tokens).
ARITY = {"M": 2, "L": 2, "T": 2, "H": 1, "V": 1, "C": 6, "S": 4, "Q": 4, "A": 7, "Z": 0}


def path_points(d: str) -> List[Tuple[float, float]]:
    """Return absolute points of an SVG path (endpoints only)."""
    tokens = re.findall(r"[MmLlHhVvCcSsQqTtAaZz]|[-+]?(?:\d*\.\d+|\d+\.?)(?:[eE][-+]?\d+)?", d)
    x = y = 0.0
    start = (0.0, 0.0)
    points: List[Tuple[float, float]] = []
    i = 0
    cmd = "M"
    while i < len(tokens):
        tok = tokens[i]
        if COMMAND.fullmatch(tok):
            cmd = tok
            i += 1
            if cmd.upper() == "Z":
                x, y = start
                continue
        upper = cmd.upper()
        arity = ARITY[upper]
        if arity == 0:
            continue
        args: List[float] = []
        while len(args) < arity and i < len(tokens) and not COMMAND.fullmatch(tokens[i]):
            args.append(float(tokens[i]))
            i += 1
        if len(args) < arity:
            break
        rel = cmd.islower()
        if upper in ("M", "L", "T"):
            nx, ny = args[-2], args[-1]
            x, y = (x + nx, y + ny) if rel else (nx, ny)
            if upper == "M":
                start = (x, y)
                cmd = "l" if rel else "L"  # subsequent pairs are implicit lineto
        elif upper == "H":
            x = x + args[0] if rel else args[0]
        elif upper == "V":
            y = y + args[0] if rel else args[0]
        elif upper == "C":
            nx, ny = args[-2], args[-1]
            x, y = (x + nx, y + ny) if rel else (nx, ny)
        elif upper == "S" or upper == "Q":
            nx, ny = args[-2], args[-1]
            x, y = (x + nx, y + ny) if rel else (nx, ny)
        elif upper == "A":
            nx, ny = args[-2], args[-1]
            x, y = (x + nx, y + ny) if rel else (nx, ny)
        points.append((x, y))
    return points


def star_history(repos: List[str], months_back: int = 6, use_github: bool = True) -> Tuple[List[dict], List[str]]:
    """Parse the Star-History SVG chart into per-repo star series."""
    notes: List[str] = []
    html = fetch(STAR_HISTORY.format(repos=",".join(repos)))
    ticks = []
    for m in re.finditer(r"<text([^>]*)>(.*?)</text>", html, re.S):
        label = re.sub(r"<[^>]+>", "", m.group(2)).strip()
        tr = re.search(r"translate\(([-\d.]+) ([-\d.]+)\)", m.group(1))
        if tr:
            ticks.append((label, float(tr.group(1)), float(tr.group(2))))

    year_anchors = [(int(l), x) for l, x, _ in ticks if re.fullmatch(r"(19|20)\d{2}", l)]
    month_anchors_raw = [(MONTHS[l.lower()], x) for l, x, _ in ticks if l.lower() in MONTHS]
    star_ticks = [(int(l[:-1]) * 1000, y) for l, _, y in ticks if re.fullmatch(r"\d+K", l)]
    if len(star_ticks) < 2:
        raise RuntimeError("star-history: 未能解析星级刻度")

    anchors = [(x, date(yy, 1, 1).toordinal()) for yy, x in year_anchors]
    for month, x in month_anchors_raw:
        before = [yy for yy, yx in year_anchors if yx <= x + 1]
        yy = before[-1] if before else (year_anchors[0][0] if year_anchors else date.today().year)
        anchors.append((x, date(yy, month, 1).toordinal()))
    if len(anchors) < 2:
        raise RuntimeError("star-history: 未能解析时间轴刻度")

    # least-squares fit x(px) -> day ordinal, robust across year- and month-labelled axes
    n = len(anchors)
    mx = sum(x for x, _ in anchors) / n
    my = sum(d for _, d in anchors) / n
    var = sum((x - mx) ** 2 for x, _ in anchors)
    if var == 0:
        raise RuntimeError("star-history: 时间轴刻度无法定标")
    slope = sum((x - mx) * (d - my) for x, d in anchors) / var
    intercept = my - slope * mx

    star_ticks.sort(key=lambda t: -t[1])  # ascending stars == descending y
    (s0, s0_y), (s1, s1_y) = star_ticks[0], star_ticks[-1]
    px_per_star = (s0_y - s1_y) / (s1 - s0)

    def x_to_date(x: float) -> date:
        return date.fromordinal(int(round(slope * x + intercept)))

    def y_to_stars(y: float) -> int:
        return int(round(s0 + (s0_y - y) / px_per_star))

    # map every curve to its repo through the legend swatch colours: the chart draw
    # order is not the request order.
    colors = re.findall(r'<rect[^>]*style="fill:(#[0-9a-fA-F]{6})"', html)
    labels = [re.sub(r"<[^>]+>", "", m).strip() for m in re.findall(r'<text[^>]*x="42"[^>]*>(.*?)</text>', html)]
    by_slug = {r.lower(): r for r in repos}
    color_to_repo: Dict[str, str] = {}
    for color, label in zip(colors, labels):
        repo = by_slug.get(label.lower())
        if repo:
            color_to_repo[color] = repo
    series: Dict[str, List[Tuple[float, float]]] = {}
    for color, d in re.findall(r'<path fill="none" stroke="(#[0-9a-fA-F]{6})" d="([^"]+)"', html):
        repo = color_to_repo.get(color)
        if repo:
            series[repo] = path_points(d)
    missing = [r for r in repos if r not in series]
    if missing:
        notes.append(f"star-history: 图例中未找到 {', '.join(missing)}")
    out = []
    today = date.today()
    checkpoints = []
    for back in (0, 1, 3, months_back):
        m = today.month - back
        y = today.year + (m - 1) // 12
        m = (m - 1) % 12 + 1
        checkpoints.append((f"{back} 个月前" if back else "最新", date(y, m, min(today.day, 28))))

    for repo in repos:
        points: List[Tuple[float, float]] = series.get(repo) or []
        if not points:
            notes.append(f"{repo}: 曲线无可解析点")
            continue
        timed = sorted(((x_to_date(x).toordinal(), y_to_stars(y)) for x, y in points), key=lambda t: t[0])
        row: Dict[str, Any] = {"repo": repo}

        # "now": GitHub API is authoritative; without it use the chart's last point
        chart_tail = {"date": x_to_date(points[-1][0]).isoformat(), "stars": y_to_stars(points[-1][1])}
        count = github_stars(repo, today) if use_github else None
        if count:
            row["最新"] = {"date": today.isoformat(), "stars": count}
        else:
            if use_github:
                notes.append(f"{repo}: GitHub API 未取到，现值用曲线末点")
            row["最新"] = chart_tail

        # history: linear interpolation between the two points bracketing the target date
        for label, when in checkpoints[1:]:
            target = when.toordinal()
            if target <= timed[0][0]:
                pick = timed[0]
            elif target >= timed[-1][0]:
                pick = timed[-1]
            else:
                pick = timed[0]
                for (d0, s0_), (d1, s1_) in zip(timed, timed[1:]):
                    if d0 <= target <= d1:
                        span = d1 - d0 or 1
                        pick = (target, int(round(s0_ + (s1_ - s0_) * (target - d0) / span)))
                        break
            row[label] = {"date": date.fromordinal(pick[0]).isoformat(), "stars": pick[1]}
        out.append(row)

    if series:
        lag = x_to_date(max(pts[-1][0] for pts in series.values())).isoformat()
        src = "现值为 GitHub API 当日读数" if use_github and all("最新" in row for row in out) else f"现值为 star-history 曲线末点（{lag}）"
        notes.append(f"{src}；历史点为曲线按日线性插值")
    return out, notes


def posttrainbench(top_n: int = 10) -> Tuple[List[dict], dict]:
    raw = fetch(PTB_SCORES)
    body = raw.split("=", 1)[1].strip().rstrip(";")
    data = json.loads(body)
    scores = data.get("aggregatedScores", {})
    rows = []
    for agent, value in scores.items():
        if not isinstance(value, dict):
            continue
        rows.append(
            {
                "agent": agent,
                "avg": round(float(value.get("avg", 0)), 2),
                "std": round(float(value.get("std", 0)), 2),
                "n": value.get("n"),
            }
        )
    rows.sort(key=lambda r: -r["avg"])
    meta = {
        "resultsVersion": data.get("resultsVersion"),
        "benchmarkKeys": data.get("benchmarkKeys", []),
        "benchmarkWeights": data.get("benchmarkWeights", {}),
        "agents": len(rows),
    }
    return rows[:top_n], meta


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repos", default="", help="comma-separated owner/repo list for Star-History")
    parser.add_argument("--months", type=int, default=6, help="how far back to sample the trend")
    parser.add_argument("--top", type=int, default=10, help="rows in the PostTrainBench table")
    parser.add_argument("--json", action="store_true", help="emit JSON instead of Markdown")
    parser.add_argument("--no-github", action="store_true", help="skip GitHub API calls (rate-limit friendly)")
    args = parser.parse_args()

    repos = [r.strip() for r in args.repos.split(",") if r.strip()]
    payload: dict = {"generated_at": date.today().isoformat()}
    failures = 0

    if repos:
        try:
            payload["star_history"], payload["star_notes"] = star_history(repos, args.months, not args.no_github)
        except Exception as exc:  # noqa: BLE001
            payload["star_history"], payload["star_notes"] = [], [f"star-history 抓取失败: {exc}"]
            failures += 1
    else:
        payload["star_history"], payload["star_notes"] = [], ["未提供 --repos"]

    try:
        payload["posttrainbench"], payload["ptb_meta"] = posttrainbench(args.top)
    except Exception as exc:  # noqa: BLE001
        payload["posttrainbench"], payload["ptb_meta"] = [], {"error": str(exc)}
        failures += 1

    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print("### Star-History 趋势\n")
        if payload["star_history"]:
            heads = ["最新", "1 个月前", "3 个月前", f"{args.months} 个月前"]
            names = {"最新": "现在", "1 个月前": "1 月前", "3 个月前": "3 月前", f"{args.months} 个月前": f"{args.months} 月前"}
            print("| 仓库 | " + " | ".join(names[h] for h in heads) + " |")
            print("|------|" + "|".join(["------"] * len(heads)) + "|")
            for row in payload["star_history"]:
                cells = [f"{row[h]['stars']:,}（{row[h]['date']}）" for h in heads]
                print(f"| {row['repo']} | " + " | ".join(cells) + " |")
        else:
            print("（无数据）")
        if payload["star_notes"]:
            print("\n说明：" + "；".join(payload["star_notes"]))

        print("\n### PostTrainBench\n")
        meta = payload["ptb_meta"]
        if payload["posttrainbench"]:
            print(
                f"榜单 {meta.get('resultsVersion')} · {meta.get('agents')} 个 Agent · "
                f"加权基准 {', '.join(meta.get('benchmarkKeys', []))}\n"
            )
            print("| # | Agent | 加权均分 | std | n |")
            print("|---|-------|----------|-----|---|")
            for i, row in enumerate(payload["posttrainbench"], 1):
                print(f"| {i} | {row['agent']} | {row['avg']} | {row['std']} | {row['n']} |")
        else:
            print("（无数据）\n" + str(meta.get("error", "")))

    if failures == 2:
        return 1
    return 3 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())