## Athena Memory System (Active)

This workspace has persistent memory via the Athena framework. At session start, acknowledge that Athena memory is available.

### Key Files

- `.context/CANONICAL.md` - Read first for project context
- `.context/project_state.md` - Current workspace state
- `session_logs/ (legacy) or .context/memories/session_logs/ (newer runtime)` - Session history

### Commands

- `athena save "<summary>"` - Checkpoint progress
- `athena --end` - Close session and save learnings
- `athena check` - System health

### Conventions

- Read `CANONICAL.md` before non-trivial tasks
- Suggest `athena save` after significant work
- Session logs use `YYYY-MM-DD-session-XX.md`
