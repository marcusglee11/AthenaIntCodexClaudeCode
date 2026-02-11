#!/usr/bin/env python3
"""Claude SessionEnd hook: final Athena checkpoint + close session."""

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
)


def main() -> int:
    payload = parse_stdin_json(sys.stdin.read())
    cwd = payload.get("cwd") or os.getenv("CLAUDE_PROJECT_DIR")
    root = resolve_workspace_root(cwd)

    if not is_athena_workspace(root):
        print(json.dumps(continue_output()))
        return 0

    ok, status = ensure_session(root)
    if not ok:
        log(f"SessionEnd: ensure_session failed root={root} reason={status}")
        print(json.dumps(continue_output()))
        return 0

    stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    summary = f"Final checkpoint: Claude Code SessionEnd @ {stamp}"

    rc1, out1, err1 = run_athena(root, ["save", summary], timeout=30)
    rc2, out2, err2 = run_athena(root, ["--end"], timeout=60)

    if rc1 == 0:
        mark_checkpoint(root)

    log(
        "SessionEnd: "
        f"save_rc={rc1} end_rc={rc2} root={root} "
        f"save_err={err1 or out1} end_err={err2 or out2}"
    )

    print(json.dumps(continue_output()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
