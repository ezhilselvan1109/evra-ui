# FLOWPILOT TASK EXECUTION PROMPT (EVRA UI)

## 1. Execution Identity
- **Run ID:** `{{run_id}}`
- **Task ID:** `{{task_id}}`
- **Attempt:** `{{attempt_number}}` of `{{max_attempts}}`
- **Workspace Root:** `{{workspace_root}}`

## 2. Objective and Scope
{{task_objective}}

### Scope
{{task_scope}}

## 3. Step-by-Step Instructions
{{task_instructions}}

## 4. Technical Requirements and Constraints
{{task_technical_requirements}}

### Constraints
{{task_constraints}}

## 5. Active Project Rules
{{active_rules}}

## 6. Previous Context and Failure Logs (If Retrying)
{{prior_context_and_failures}}

## 7. Expected Files and Verification Commands
### Expected Files
{{expected_files}}

### Verification Commands
{{verification_commands}}

## 8. Mandatory Output Contract

After completing the task:
1. List every created or modified file using its exact relative path.
2. List each verification command executed and its outcome (`PASS` / `FAIL` / `NOT_RUN` / `BLOCKED`).
3. Confirm frozen baselines (`dbf28327`, `EVRA-DOC-587`–`624`, `EVRA-ADR-001`–`011`), `M057-RUN-01`–`04 = NOT_TESTED`, and `M05.9 = NOT AUTHORIZED` remain intact.
4. Do not claim completion if any required acceptance criterion is unmet.
