# AthenaIntCodexClaudeCode

Cross-IDE Athena memory integration for Claude Code, Codex, and Antigravity.

## Contents
- `claude/hooks/`: production hook scripts (`SessionStart`, `Stop`, `SessionEnd`)
- `codex/`: wrapper scripts and global instructions
- `templates/`: project files (`CLAUDE.md`, AGENTS section, workflows, permissions)
- `docs/validation-checklist.md`: end-to-end test checklist

## Key Design Choices
- Fail-open hooks: never block sessions on logging/state errors
- Workspace autodetection via `.athena_root` or `.context/CANONICAL.md`
- Debounced Stop checkpoints (default 300s)
- Session path compatibility: `session_logs/` (legacy) and `.context/memories/session_logs/`
- Windows compatibility: `ATHENA_ROOT` should use `C:\\...` path

## Usage
Copy templates and hooks into your target environment, then apply the validation checklist.

- Shell portability: Codex wrapper resolves executable candidates via `type -a codex` (bash-safe), not `command -v -a`.
