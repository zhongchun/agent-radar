#!/usr/bin/env python3
"""Send a Markdown card for the daily AI Agent report to a Feishu chat (app API).

Plain text messages in Feishu do not render Markdown; an interactive card with
``lark_md`` elements does (bold, links, emoji, line breaks).

Configuration (first match wins):
  1. environment: FEISHU_APP_ID / FEISHU_APP_SECRET / FEISHU_CHAT_ID
  2. --env-file FILE
  3. $HERMES_HOME/.env (usually ~/.hermes/.env)

Usage:
  python3 scripts/send_feishu.py --date 20261130 \
      --report 202611/agent-report-20261130.md --summary-file summary.md
  python3 scripts/send_feishu.py --date 20261130 --report ... --dry-run

Exit codes: 0 sent (or dry-run), 1 delivery failure, 2 config error.
"""

import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Optional

DEFAULT_REPO = "https://github.com/zhongchun/agent-radar"
DEFAULT_BRANCH = "main"
API_BASE = "https://open.feishu.cn/open-apis"


def read_env_file(path: Path) -> dict:
    values = {}
    if not path.is_file():
        return values
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        values[key.strip()] = value.strip().strip('"').strip("'")
    return values


def resolve_config(env_file: Optional[str]) -> dict:
    values = {}
    for candidate in (
        Path(os.environ.get("HERMES_HOME", "~/.hermes")).expanduser() / ".env",
        Path.cwd() / ".feishu.env",
    ):
        values.update(read_env_file(candidate))
    if env_file:
        values.update(read_env_file(Path(env_file).expanduser()))
    for key in ("FEISHU_APP_ID", "FEISHU_APP_SECRET", "FEISHU_CHAT_ID"):
        if os.environ.get(key):
            values[key] = os.environ[key]
    return values


def read_summary(args) -> str:
    if args.summary:
        return args.summary
    if args.summary_file:
        return Path(args.summary_file).read_text(encoding="utf-8")
    if not sys.stdin.isatty():
        return sys.stdin.read()
    return ""


def build_card(args, summary: str) -> dict:
    report_rel = str(args.report).lstrip("./")
    report_url = f"{args.repo_url.rstrip('/')}/blob/{args.branch}/{report_rel}"
    elements = []

    if summary.strip():
        elements.append(
            {"tag": "div", "text": {"tag": "lark_md", "content": summary.strip()}}
        )
        elements.append({"tag": "hr"})

    elements.append(
        {
            "tag": "div",
            "text": {"tag": "lark_md", "content": f"📄 [查看完整报告]({report_url})"},
        }
    )
    elements.append(
        {
            "tag": "note",
            "elements": [
                {"tag": "plain_text", "content": "由 Hermes Agent 定时任务生成 · Asia/Shanghai"}
            ],
        }
    )
    return {
        "config": {"wide_screen_mode": True},
        "header": {
            "title": {"tag": "plain_text", "content": args.title or f"🤖 AI Agent 日报 · {args.date}"},
            "template": "blue",
        },
        "elements": elements,
    }


def post_json(url: str, payload: dict, token: Optional[str] = None) -> tuple[int, dict]:
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    headers = {"Content-Type": "application/json; charset=utf-8"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(url, data=body, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            return response.status, json.loads(response.read().decode("utf-8", "replace"))
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8", "replace")
        try:
            return exc.code, json.loads(raw)
        except json.JSONDecodeError:
            return exc.code, {"raw": raw}
    except urllib.error.URLError as exc:
        return 0, {"raw": f"network error: {exc.reason}"}


def tenant_token(app_id: str, app_secret: str):
    status, data = post_json(
        f"{API_BASE}/auth/v3/tenant_access_token/internal",
        {"app_id": app_id, "app_secret": app_secret},
    )
    token = data.get("tenant_access_token")
    if status != 200 or not token:
        raise RuntimeError(f"tenant_access_token failed: HTTP {status} {data}")
    return token


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--date", required=True, help="report date, YYYYMMDD")
    parser.add_argument("--report", required=True, help="report path relative to repo root")
    parser.add_argument("--title", default=None, help="card title")
    parser.add_argument("--summary", default=None, help="summary text (Markdown/lark_md)")
    parser.add_argument("--summary-file", default=None, help="file containing summary text")
    parser.add_argument("--chat-id", default=None, help="Feishu chat_id (oc_...)")
    parser.add_argument("--repo-url", default=DEFAULT_REPO)
    parser.add_argument("--branch", default=DEFAULT_BRANCH)
    parser.add_argument("--env-file", default=None)
    parser.add_argument("--dry-run", action="store_true", help="print payload, send nothing")
    args = parser.parse_args()

    summary = read_summary(args)
    card = build_card(args, summary)
    payload = {"msg_type": "interactive", "card": card}

    if args.dry_run:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0

    cfg = resolve_config(args.env_file)
    chat_id = args.chat_id or cfg.get("FEISHU_CHAT_ID")
    app_id, app_secret = cfg.get("FEISHU_APP_ID"), cfg.get("FEISHU_APP_SECRET")
    if not (chat_id and app_id and app_secret):
        missing = [
            name
            for name, value in (
                ("chat_id (--chat-id / FEISHU_CHAT_ID)", chat_id),
                ("FEISHU_APP_ID", app_id),
                ("FEISHU_APP_SECRET", app_secret),
            )
            if not value
        ]
        print(f"missing config: {', '.join(missing)}", file=sys.stderr)
        return 2

    token = tenant_token(app_id, app_secret)
    status, data = post_json(
        f"{API_BASE}/im/v1/messages?receive_id_type=chat_id",
        {"receive_id": chat_id, "msg_type": "interactive", "content": json.dumps(card, ensure_ascii=False)},
        token=token,
    )
    if status >= 400 or data.get("code") not in (0, None):
        print(f"feishu card delivery failed: HTTP {status} {json.dumps(data, ensure_ascii=False)}", file=sys.stderr)
        return 1
    print(f"sent card: {args.date} -> {chat_id} (message_id={data.get('data', {}).get('message_id', '?')})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
