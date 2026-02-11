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

## Codex Delegation (MCP)

When implementation work is needed, delegate to Codex via the `codex` MCP tool.

- Use `approval-policy: "on-request"` and `sandbox: "workspace-write"` for delegated builds.
- Provide clear, scoped implementation prompts with target files and acceptance checks.
- After Codex finishes, review results with `git diff` and targeted file reads.
- Use `codex-reply` with thread continuity for follow-up fixes.

Preferred delegation:
- Multi-file implementation
- Boilerplate generation
- Test writing

Keep in Claude:
- Single-file quick edits
- Config tweaks
- Planning and review decisions

## Task Coordination (Fallback)

When MCP is unavailable or work is long-running:

- Write plans to `.tasks/<task-name>.md`.
- Claude owns `Plan` and `Review` sections.
- Codex owns `Build Notes` and status updates.
- For review requests, read `git diff` and update the task file `Review` section.
