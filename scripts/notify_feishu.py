#!/usr/bin/env python3
"""Send the daily AI Agent report summary to a Feishu (Lark) custom-bot webhook.

Configuration (first match wins):
  1. environment variables FEISHU_WEBHOOK_URL / FEISHU_WEBHOOK_SECRET
  2. --env-file FILE
  3. ./.feishu.env (repository root, git-ignored)
  4. $DSH_HOME/.feishu.env (usually ~/.dsh/.feishu.env)

Exit codes: 0 sent or skipped (no webhook configured), 1 delivery failure.
"""

import argparse
import base64
import hashlib
import hmac
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Optional, Tuple

DEFAULT_REPO = "https://github.com/zhongchun/agent-radar"
DEFAULT_BRANCH = "main"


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


def resolve_config(env_file: Optional[str]) -> Tuple[Optional[str], Optional[str]]:
    values = {}
    home = Path(os.environ.get("DSH_HOME", "~/.dsh")).expanduser()
    for candidate in (home / ".feishu.env", Path.cwd() / ".feishu.env"):
        values.update(read_env_file(candidate))
    if env_file:
        values.update(read_env_file(Path(env_file).expanduser()))

    url = os.environ.get("FEISHU_WEBHOOK_URL") or values.get("FEISHU_WEBHOOK_URL")
    secret = os.environ.get("FEISHU_WEBHOOK_SECRET") or values.get("FEISHU_WEBHOOK_SECRET")
    return (url or None), (secret or None)


def read_summary(args) -> str:
    if args.summary:
        return args.summary
    if args.summary_file:
        return Path(args.summary_file).read_text(encoding="utf-8")
    if not sys.stdin.isatty():
        return sys.stdin.read()
    return ""


def sign(secret: str, timestamp: int) -> str:
    string_to_sign = f"{timestamp}\n{secret}"
    digest = hmac.new(string_to_sign.encode("utf-8"), digestmod=hashlib.sha256).digest()
    return base64.b64encode(digest).decode("utf-8")


def build_payload(args, summary: str) -> dict:
    report_rel = str(args.report).lstrip("./")
    report_url = f"{args.repo_url.rstrip('/')}/blob/{args.branch}/{report_rel}"
    elements = [{"tag": "hr"}]

    if summary.strip():
        elements.append(
            {
                "tag": "div",
                "text": {"tag": "lark_md", "content": "**今日要点**\n" + summary.strip()},
            }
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
                {"tag": "plain_text", "content": "由 Hermes Agent 定时任务自动生成 · Asia/Shanghai"}
            ],
        }
    )

    card = {
        "config": {"wide_screen_mode": True},
        "header": {
            "title": {"tag": "plain_text", "content": args.title},
            "template": "blue",
        },
        "elements": elements,
    }
    return {"msg_type": "interactive", "card": card}


def post(url: str, payload: dict) -> Tuple[int, str]:
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    request = urllib.request.Request(
        url, data=body, headers={"Content-Type": "application/json; charset=utf-8"}
    )
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            return response.status, response.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read().decode("utf-8", "replace")
    except urllib.error.URLError as exc:
        return 0, f"network error: {exc.reason}"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--date", required=True, help="report date, YYYYMMDD")
    parser.add_argument("--report", required=True, help="report path relative to repo root")
    parser.add_argument("--title", default=None, help="card title")
    parser.add_argument("--summary", default=None, help="summary text (markdown)")
    parser.add_argument("--summary-file", default=None, help="file containing summary text")
    parser.add_argument("--repo-url", default=DEFAULT_REPO)
    parser.add_argument("--branch", default=DEFAULT_BRANCH)
    parser.add_argument("--env-file", default=None)
    parser.add_argument("--dry-run", action="store_true", help="print payload, send nothing")
    args = parser.parse_args()

    if not args.title:
        args.title = f"🤖 AI Agent 日报 · {args.date}"

    summary = read_summary(args)
    payload = build_payload(args, summary)
    url, secret = resolve_config(args.env_file)

    if secret:
        timestamp = int(time.time())
        payload["timestamp"] = str(timestamp)
        payload["sign"] = sign(secret, timestamp)

    if args.dry_run:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0

    if not url:
        print(
            "skipped: FEISHU_WEBHOOK_URL not configured "
            "(set it in ./.feishu.env or the environment)",
            file=sys.stderr,
        )
        return 0

    status, body = post(url, payload)
    try:
        response = json.loads(body)
    except json.JSONDecodeError:
        response = {}
    code = response.get("code", response.get("StatusCode", 0))
    if status >= 400 or code not in (0, None):
        print(f"feishu delivery failed: HTTP {status} {body}", file=sys.stderr)
        return 1
    print(f"sent: {args.title} ({args.report})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
