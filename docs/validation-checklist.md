# Validation Checklist

1. Start Claude Code in Athena workspace and confirm first response acknowledges Athena memory active.
2. Trigger several responses and verify Stop hook debounce (no checkpoint spam).
3. End Claude session and verify final checkpoint + `athena --end`.
4. Start Codex from Athena workspace and confirm wrapper prints Athena active banner.
5. In Codex, read CANONICAL and run `athena save "validation"`.
6. Open Antigravity and run `/start`, `/save`, `/end` workflows.
7. Confirm continuity across tools via latest session log content.
8. Resolver regression: run `type -a codex` and verify wrapper excludes itself and selects a real codex binary.
9. Non-Athena regression: run `codex --version` outside Athena workspace and confirm no `codex executable not found` error.
10. Athena regression: run `codex --version` inside Athena workspace and confirm wrapper banner appears plus codex executes.
