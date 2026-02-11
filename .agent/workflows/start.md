---
description: Boot Athena session and load persistent memory
---

# /start - Athena Boot

## Execution

// turbo

```bash
athena
```

## Outcome

- Creates or resumes today's session in `session_logs/ (legacy) or .context/memories/session_logs/ (newer runtime)`
- Loads workspace memory context
- Confirms system readiness

## Manual Fallback

- Verify `.athena_root` exists
- Run `athena check`
- Inspect `.context/CANONICAL.md`

#workflow #boot #start
