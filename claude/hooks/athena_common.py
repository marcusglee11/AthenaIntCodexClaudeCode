#!/usr/bin/env python3
"""Shared Athena helpers for Claude hooks."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import time
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Optional, Tuple

HOOKS_DIR = Path(__file__).resolve().parent
LOG_PATH = HOOKS_DIR / "athena-hooks.log"


def log(msg: str) -> None:
    """Best-effort logging that never raises."""
    try:
        LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
        stamp = datetime.now().isoformat(timespec="seconds")
        with LOG_PATH.open("a", encoding="utf-8") as f:
            f.write(f"[{stamp}] {msg}\n")
    except Exception:
        pass


def parse_stdin_json(raw: str) -> Dict[str, Any]:
    if not raw.strip():
        return {}
    try:
        data = json.loads(raw)
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def resolve_workspace_root(cwd: Optional[str]) -> Optional[Path]:
    candidates = []
    if cwd:
        candidates.append(Path(cwd).expanduser())
    env_root = os.getenv("ATHENA_ROOT")
    if env_root:
        candidates.append(Path(env_root).expanduser())
    if not candidates:
        candidates.append(Path.cwd())

    seen = set()
    for base in candidates:
        try:
            base = base.resolve()
        except Exception:
            continue
        if base in seen:
            continue
        seen.add(base)
        for current in [base] + list(base.parents):
            if (current / ".athena_root").exists():
                return current
            if (current / ".context" / "CANONICAL.md").exists():
                return current
    return None


def is_athena_workspace(root: Optional[Path]) -> bool:
    if not root:
        return False
    return (root / ".context" / "CANONICAL.md").exists() or (root / ".athena_root").exists()


def _athena_base_cmd() -> Optional[list[str]]:
    if shutil.which("athena"):
        return ["athena"]
    if shutil.which("python3"):
        return ["python3", "-m", "athena"]
    if shutil.which("python"):
        return ["python", "-m", "athena"]
    return None


def run_athena(root: Path, args: list[str], timeout: int = 30) -> Tuple[int, str, str]:
    base = _athena_base_cmd()
    if not base:
        return 127, "", "athena executable not found"

    env = os.environ.copy()
    env["ATHENA_ROOT"] = str(root)
    env["PYTHONIOENCODING"] = "utf-8"

    cmd = [*base, *args]
    try:
        proc = subprocess.run(
            cmd,
            cwd=str(root),
            env=env,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
        return proc.returncode, proc.stdout.strip(), proc.stderr.strip()
    except Exception as exc:
        return 1, "", str(exc)


def _today_prefix() -> str:
    return datetime.now().strftime("%Y-%m-%d") + "-session-"


def _session_log_dirs(root: Path) -> list[Path]:
    # Legacy first: current runtime in this workspace uses root/session_logs.
    return [
        root / "session_logs",
        root / ".context" / "memories" / "session_logs",
    ]


def _iter_session_files(root: Path):
    for logs in _session_log_dirs(root):
        if logs.exists():
            yield from logs.glob("*.md")


def latest_session(root: Path) -> Optional[str]:
    files = sorted(_iter_session_files(root), key=lambda p: p.stat().st_mtime, reverse=True)
    return files[0].name if files else None


def ensure_session(root: Path) -> Tuple[bool, str]:
    today_pattern = f"{_today_prefix()}*.md"

    for logs in _session_log_dirs(root):
        if logs.exists() and list(logs.glob(today_pattern)):
            return True, "existing"

    created_dir = None
    for logs in _session_log_dirs(root):
        try:
            logs.mkdir(parents=True, exist_ok=True)
            created_dir = logs
            break
        except Exception:
            continue

    if created_dir is None:
        return False, "unable_to_create_logs_dir"

    rc, out, err = run_athena(root, [], timeout=90)
    if rc != 0:
        return False, (err or out or f"boot_failed_rc_{rc}")

    for logs in _session_log_dirs(root):
        if logs.exists() and list(logs.glob(today_pattern)):
            return True, "booted"

    return False, "boot_ran_but_no_session_file"


def _autosave_state_file(root: Path) -> Path:
    return root / ".agent" / "state" / "integration" / "last_autosave.json"


def should_checkpoint(root: Path, debounce_seconds: int = 300) -> Tuple[bool, int]:
    state_file = _autosave_state_file(root)
    now = int(time.time())
    if not state_file.exists():
        return True, 0

    try:
        data = json.loads(state_file.read_text(encoding="utf-8"))
        last = int(data.get("last_epoch", 0))
    except Exception:
        return True, 0

    delta = now - last
    if delta >= debounce_seconds:
        return True, 0

    return False, debounce_seconds - delta


def mark_checkpoint(root: Path) -> None:
    """Best-effort checkpoint marker write; never raises."""
    try:
        state_file = _autosave_state_file(root)
        state_file.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "last_epoch": int(time.time()),
            "last_iso": datetime.now().isoformat(timespec="seconds"),
        }
        state_file.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    except Exception:
        pass


def session_start_output(message: str) -> Dict[str, Any]:
    return {
        "continue": True,
        "hookSpecificOutput": {
            "hookEventName": "SessionStart",
            "additionalContext": message,
        },
    }


def continue_output(system_message: Optional[str] = None) -> Dict[str, Any]:
    out: Dict[str, Any] = {"continue": True}
    if system_message:
        out["systemMessage"] = system_message
    return out
