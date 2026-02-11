# Codex Global Instructions

## Athena Workspace Detection

When the working directory (or any parent) contains both:

- `.athena_root`
- `.context/CANONICAL.md`

then Athena memory is active for this session.

## Required Behavior in Athena Workspaces

- Acknowledge in your first response that Athena memory is available.
- Consult `.context/CANONICAL.md` and `.context/project_state.md` before non-trivial tasks.
- Use `.context/memories/session_logs/` for continuity across sessions.
- Suggest `athena save "<summary>"` after significant milestones.

## Safety

If Athena commands fail, continue the task and report the failure briefly.
