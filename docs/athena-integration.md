# Athena Cross-IDE Integration

## Scope

This integration enables Athena memory behavior across Claude Code, Codex, and Antigravity in the `MyAgent` workspace.

## Components

- Claude hooks in `~/.claude/hooks/`
- Global Claude hook registration in `~/.claude/settings.json`
- Codex wrapper `~/bin/codex-athena`
- Codex global instructions `~/.codex/instructions.md`
- Project docs/rules in `CLAUDE.md` and `AGENTS.md`

## Runtime Behavior

1. Session start: Athena workspace is detected from `cwd` markers.
2. Athena boot runs if no session exists for today.
3. Claude receives additional context: memory is active.
4. Stop hooks trigger debounced autosave checkpoints.
5. Session end performs final checkpoint and `athena --end`.

## Troubleshooting

- Hook log: `~/.claude/hooks/athena-hooks.log`
- Validate CLI: `athena check`
- Validate marker: `.athena_root`
- Validate context: `.context/CANONICAL.md`

## Rollback

Backups are in `~/.claude/backups/athena-integration-<timestamp>/`.
Restore files from that folder if rollback is needed.
