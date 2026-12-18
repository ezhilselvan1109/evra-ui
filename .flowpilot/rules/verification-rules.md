# Independent Verification Rules

- Never transition a task directly from `RUNNING` to `COMPLETED` without passing independent `FileExistsVerifier` and `CommandVerifier` checks.
- Report every verification check strictly as `PASS`, `FAIL`, `NOT_RUN`, or `BLOCKED`; never claim a missing or skipped check passed.
- Require non-zero regular-file outputs for `# Expected Files` and zero shell metacharacters (`|`, `;`, `&`, `` ` ``, `>`, `<`, `$()`) in `# Verification Commands`.
- Do not fabricate PNG screenshots, showcase captures, Figma links, or runtime test passes (`M057-RUN-01`–`04` remain `NOT_TESTED`). Under `DEC-FP-006`, authentic browser-rendered PNGs from local SVG/HTML UI/UX artboards are valid empirical visual proofs.
