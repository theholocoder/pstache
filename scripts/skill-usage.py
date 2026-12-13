#!/usr/bin/env python3
"""Count skill loads from Claude Code transcripts and the OpenCode database.

A Claude Code skill load is a meta user message that starts with
"Base directory for this skill: <path>". It carries a sourceToolUseID when the
model loaded the skill (auto) and none when the user typed the slash command.
OpenCode records every skill load as a `skill` tool call.
"""

import argparse
import datetime as dt
import glob
import json
import os
import re
import sqlite3
import sys
from collections import Counter, defaultdict

MARKER = "Base directory for this skill: "
CLAUDE_PROJECTS = os.path.expanduser("~/.claude/projects")
OPENCODE_DB = os.path.expanduser("~/.local/share/opencode/opencode.db")
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def parse_args():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    window = p.add_mutually_exclusive_group()
    window.add_argument("--days", type=int, default=14, help="window in days, 0 for all history (default 14)")
    window.add_argument("--since", type=dt.date.fromisoformat, help="start date, YYYY-MM-DD")
    p.add_argument("--merge", action="store_true", help="group by bare skill name across sources")
    p.add_argument("--no-opencode", action="store_true", help="skip the OpenCode database")
    p.add_argument("--catalog", default=REPO, help="pstache repo whose skills/ and _incubating/ are checked for zero loads")
    return p.parse_args()


def window_start(args):
    if args.since:
        return dt.datetime.combine(args.since, dt.time(), dt.timezone.utc)
    if args.days == 0:
        return None
    return dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=args.days)


def directory_marketplaces():
    try:
        with open(os.path.expanduser("~/.claude/plugins/known_marketplaces.json")) as f:
            known = json.load(f)
    except (OSError, json.JSONDecodeError):
        return {}
    return {m["installLocation"].rstrip("/") + "/": name for name, m in known.items() if "installLocation" in m}


MARKETPLACES = directory_marketplaces()


def source_of(path):
    m = re.search(r"/plugins/cache/[^/]+/([^/]+)/", path)
    if m:
        return m.group(1)
    for location, name in MARKETPLACES.items():
        if path.startswith(location):
            return name
    if path.startswith(os.path.expanduser("~/.claude/skills/")):
        return "user"
    if "/bundled-skills/" in path:
        return "bundled"
    if "/.claude/skills/" in path:
        return "project"
    return "other"


def first_text(message):
    content = message.get("content")
    if isinstance(content, str):
        return content
    if isinstance(content, list) and content and isinstance(content[0], dict):
        return content[0].get("text") or ""
    return ""


def claude_loads(start):
    for path in glob.iglob(os.path.join(CLAUDE_PROJECTS, "**", "*.jsonl"), recursive=True):
        with open(path, errors="ignore") as f:
            for line in f:
                if MARKER not in line:
                    continue
                try:
                    rec = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if rec.get("type") != "user" or not rec.get("isMeta"):
                    continue
                text = first_text(rec.get("message") or {})
                if not text.startswith(MARKER):
                    continue
                if start and dt.datetime.fromisoformat(rec["timestamp"].replace("Z", "+00:00")) < start:
                    continue
                skill_dir = text[len(MARKER):].split("\n", 1)[0].strip().rstrip("/")
                kind = "auto" if rec.get("sourceToolUseID") else "slash"
                yield os.path.basename(skill_dir), source_of(skill_dir), kind


def opencode_loads(start):
    if not os.path.exists(OPENCODE_DB):
        return
    con = sqlite3.connect(f"file:{OPENCODE_DB}?mode=ro", uri=True)
    since_ms = int(start.timestamp() * 1000) if start else 0
    rows = con.execute(
        "select data from part where time_created >= ? and data like '%\"tool\":\"skill\"%'", (since_ms,)
    )
    for (data,) in rows:
        try:
            name = json.loads(data)["state"]["input"]["name"]
        except (json.JSONDecodeError, KeyError, TypeError):
            continue
        yield name, "opencode", "opencode"


def catalog(repo):
    names = {}
    for folder in ("skills", "_incubating"):
        for skill_md in glob.glob(os.path.join(repo, folder, "*", "SKILL.md")):
            names[os.path.basename(os.path.dirname(skill_md))] = folder
    return names


def main():
    args = parse_args()
    start = window_start(args)
    counts = defaultdict(Counter)
    loads = list(claude_loads(start))
    if not args.no_opencode:
        loads += list(opencode_loads(start))
    for name, source, kind in loads:
        key = name if args.merge else f"{source}:{name}"
        counts[key][kind] += 1

    label = f"since {start:%Y-%m-%d}" if start else "all history"
    print(f"Skill loads, {label}. auto = model loaded it, slash = you typed it.\n")
    width = max([len(k) for k in counts] + [5])
    print(f"{'skill':<{width}}  {'auto':>5}  {'slash':>5}  {'opencode':>8}  {'total':>5}")
    for key, c in sorted(counts.items(), key=lambda kv: -sum(kv[1].values())):
        print(f"{key:<{width}}  {c['auto']:>5}  {c['slash']:>5}  {c['opencode']:>8}  {sum(c.values()):>5}")

    loaded = {k.rsplit(":", 1)[-1] for k in counts}
    unused = sorted(n for n in catalog(args.catalog) if n not in loaded)
    if unused:
        print(f"\npstache skills with no load in the window: {', '.join(unused)}")


if __name__ == "__main__":
    sys.exit(main())
