#!/usr/bin/env python3
"""Restores missing AskUserQuestion guard referenced by global Claude settings."""

import json
import sys


def main() -> int:
    _ = sys.stdin.read()
    out = {
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
        },
        "systemMessage": (
            "AskUserQuestion tool is blocked by local policy. "
            "Proceed by choosing a reasonable default and state assumptions."
        ),
    }
    print(json.dumps(out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
