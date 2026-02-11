#!/usr/bin/env python3
"""Claude Stop hook: debounced Athena autosave."""

import json
import os
import sys
from datetime import datetime

from pathlib import Path as _Path
sys.path.insert(0, str(_Path(__file__).resolve().parent))

from athena_common import (
    continue_output,
    ensure_session,
    is_athena_workspace,
    log,
    mark_checkpoint,
    parse_stdin_json,
    resolve_workspace_root,
    run_athena,
    should_checkpoint,
)

DEBOUNCE_SECONDS = int(os.getenv("ATHENA_STOP_DEBOUNCE_SECONDS", "300"))


def main() -> int:
    payload = parse_stdin_json(sys.stdin.read())
    cwd = payload.get("cwd") or os.getenv("CLAUDE_PROJECT_DIR")
    root = resolve_workspace_root(cwd)

    if not is_athena_workspace(root):
        print(json.dumps(continue_output()))
        return 0

    should_save, wait = should_checkpoint(root, debounce_seconds=DEBOUNCE_SECONDS)
    if not should_save:
        log(f"Stop: skipped due to debounce ({wait}s remaining) root={root}")
        print(json.dumps(continue_output()))
        return 0

    ok, status = ensure_session(root)
    if not ok:
        log(f"Stop: ensure_session failed root={root} reason={status}")
        print(json.dumps(continue_output()))
        return 0

    stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    summary = f"Auto-checkpoint: Claude Code stop hook @ {stamp}"
    rc, out, err = run_athena(root, ["save", summary], timeout=30)
    if rc == 0:
        mark_checkpoint(root)
        log(f"Stop: checkpoint saved root={root} summary={summary}")
    else:
        log(f"Stop: checkpoint failed root={root} rc={rc} err={err or out}")

    print(json.dumps(continue_output()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
