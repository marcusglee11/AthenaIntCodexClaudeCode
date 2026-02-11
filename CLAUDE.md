# Athena Workspace

This project uses the Athena persistent memory system. Memory is active for this session.

## Auto-Boot Enabled ⚡

Athena automatically starts with every Claude Code session via:
- **Hook**: `~/.claude/settings.json` → Start hook
- **Script**: `.agent/scripts/auto_boot.sh`
- **Permission**: Auto-approved in `~/.claude/settings.local.json`

No manual `/start` needed—Athena boots when you open the session!

## Key Memory Files

- `.context/CANONICAL.md` - Single source of truth for project context
- `.context/project_state.md` - Current state snapshot
- `session_logs/ (legacy) or .context/memories/session_logs/ (newer runtime)` - Session history (most recent = current context)

## Memory Commands

- `athena save "<summary>"` - Checkpoint to session log
- `athena --end` - Close session, extract learnings
- `athena check` - Health diagnostics
- `athena --boot` - Manual boot (rarely needed with auto-boot)

## Conventions

- Read `.context/CANONICAL.md` at start of non-trivial tasks
- After significant work, run `athena save` to checkpoint
- Session logs follow `YYYY-MM-DD-session-XX.md`
