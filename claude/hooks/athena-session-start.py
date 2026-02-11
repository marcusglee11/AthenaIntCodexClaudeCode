#!/usr/bin/env python3
"""Claude SessionStart hook: ensure Athena session + inject active memory context."""

import json
import os
import sys

from pathlib import Path as _Path
sys.path.insert(0, str(_Path(__file__).resolve().parent))

from athena_common import (
    continue_output,
    ensure_session,
    is_athena_workspace,
    latest_session,
    log,
    parse_stdin_json,
    resolve_workspace_root,
    session_start_output,
)


def main() -> int:
    payload = parse_stdin_json(sys.stdin.read())
    cwd = payload.get("cwd") or os.getenv("CLAUDE_PROJECT_DIR")
    root = resolve_workspace_root(cwd)

    if not is_athena_workspace(root):
        print(json.dumps(continue_output()))
        return 0

    ok, status = ensure_session(root)
    latest = latest_session(root)
    log(f"SessionStart: root={root} ensure_session={ok}:{status} latest={latest}")

    if ok:
        msg = (
            "[Athena Memory System: ACTIVE] This workspace uses Athena persistent memory. "
            "Primary context files: .context/CANONICAL.md, .context/project_state.md, "
            "session_logs/ (legacy) or .context/memories/session_logs/ (newer runtime). "
            "Acknowledge memory availability in your first response. "
            f"Latest session: {latest or 'none'}."
        )
    else:
        msg = (
            "[Athena Memory System: DETECTED] Athena workspace found, but automatic boot failed. "
            f"Reason: {status}. Continue normally and suggest manual athena check if needed."
        )

    print(json.dumps(session_start_output(msg)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
