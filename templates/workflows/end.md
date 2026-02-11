---
description: Close Athena session and persist learnings
---

# /end - Athena Session Close

## Execution

// turbo

```bash
athena --end
```

## Outcome

- Closes active session log
- Updates metadata and learnings
- Persists memory for next session

## Manual Fallback

- Run `athena check`
- Confirm latest file in `.context/memories/session_logs/`

#workflow #end #session
