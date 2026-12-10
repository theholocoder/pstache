#!/usr/bin/env python3
"""Check every SKILL.md in skills/ and _incubating/ against the AGENTS.md rules."""

import glob
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ALLOWED = {
    "name", "description", "license", "compatibility", "metadata",
    "disable-model-invocation", "argument-hint", "context", "agent", "allowed-tools",
}
COSTS = {"inline", "1-agent", "n-agents"}
NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    fields, current = {}, None
    for line in m.group(1).splitlines():
        if line.startswith((" ", "\t")) and current:
            fields[current] += "\n" + line
            continue
        key, _, value = line.partition(":")
        current = key.strip()
        fields[current] = value.strip()
    return fields


def check(path):
    folder = os.path.basename(os.path.dirname(path))
    text = open(path).read()
    fields = frontmatter(text)
    if fields is None:
        return ["no frontmatter"]
    errors = []
    for key in fields:
        if key not in ALLOWED:
            errors.append(f"field not allowed: {key}")
    name = fields.get("name", "")
    if name != folder:
        errors.append(f"name {name!r} does not match folder {folder!r}")
    if not NAME.match(name) or len(name) > 64:
        errors.append(f"bad name {name!r}")
    desc = fields.get("description", "")
    if not (desc.startswith('"') and desc.endswith('"')):
        errors.append("description is not quoted")
    elif len(desc) - 2 > 1024:
        errors.append(f"description is {len(desc) - 2} characters, max 1024")
    cost = re.search(r"^\s+cost:\s*(\S+)", fields.get("metadata", ""), re.M)
    if not cost or cost.group(1) not in COSTS:
        errors.append(f"metadata.cost must be one of {sorted(COSTS)}")
    lines = text.count("\n") + 1
    if lines > 500:
        errors.append(f"{lines} lines, max 500")
    prose = re.sub(r"```.*?```|`[^`\n]*`", "", text, flags=re.S)
    for link in re.findall(r"\]\(([^)#]+)\)", prose):
        if not re.match(r"[a-z]+://", link) and not os.path.exists(os.path.join(os.path.dirname(path), link)):
            errors.append(f"broken link: {link}")
    return errors


def main():
    paths = sorted(glob.glob(os.path.join(REPO, "skills", "*", "SKILL.md")) +
                   glob.glob(os.path.join(REPO, "_incubating", "*", "SKILL.md")))
    failed = 0
    for path in paths:
        errors = check(path)
        rel = os.path.relpath(path, REPO)
        if errors:
            failed += 1
            print(f"FAIL {rel}")
            for e in errors:
                print(f"  - {e}")
        else:
            print(f"ok   {rel}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
