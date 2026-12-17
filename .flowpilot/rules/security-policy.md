# Security Policy

- Enforce strict canonical workspace root containment (`d:/learning/evra-ui`) for every configured path, script, template, and task file.
- Do not introduce external symlinks resolving outside `docs/06-figma-design/tasks`.
- Preserve external `d:/learning/flowpilot` unmodified; never run destructive clean/reset/force-push commands.
- Keep experimental IDE UI adapters disabled (`allow_experimental_adapters: false`) and redact any credentials or tokens from logs and reports.
- Keep `.fig` working files outside Git (`DEC-FP-003` Option A); never introduce Git LFS configuration without separate approval.
