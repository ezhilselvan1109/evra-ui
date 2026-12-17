# FLOWPILOT — Build, Server, Session Key, React Dashboard URL & Complete CLI Reference (EVRA UI)

| Field                       | Value                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| --------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**       | `EVRA-DOC-637`                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| **Title**             | FLOWPILOT — Build, Server, Session Key, React Dashboard URL & Complete CLI Reference (EVRA UI)                                                                                                                                                                                                                                                                                                                                                               |
| **Version**           | `0.1.0`                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| **Status**            | `IN_REVIEW`                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| **Created Date**      | `2026-12-18`                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| **Updated Date**      | `2026-12-18`                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| **Owner**             | FlowPilot Workflow Architect & Repository Automation Engineer                                                                                                                                                                                                                                                                                                                                                                                                 |
| **Reviewer**          | `Ezhil` *(Maintainer)*                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| **Purpose**           | Provide an evidence-verified operational guide for building `d:\learning\flowpilot` (`v1.0.1`), running `flowpilot-server` + `flowpilot-dashboard` (React UI), obtaining the one-time / configured session bearer key, opening the exact React URL, and executing every FlowPilot CLI command against `--workspace d:\learning\evra-ui`.                                                                                                            |
| **Scope**             | Operational reference placed cleanly at `docs/06-figma-design/tasks/` root (outside `phase-*/`, untouched by `TaskManager` `phase-*/TASK-*.md` discovery). Does **not** authorize `Scope 5` (`TASK-1001`), `Scope 6` (`TASK-1002`–`1026`), or `M05.9` runtime code.                                                                                                                                                                |
| **Related Documents** | [FLOWPILOT-WORKSPACE-INITIALIZATION-REPORT.md](../FLOWPILOT-WORKSPACE-INITIALIZATION-REPORT.md), [05-FLOWPILOT-MAINTAINER-DECISION-PACKAGE.md](../05-FLOWPILOT-MAINTAINER-DECISION-PACKAGE.md), [TASK-DOCUMENT-GENERATION-REPORT.md](../TASK-DOCUMENT-GENERATION-REPORT.md), [04-M2-3-UPDATED-DOCUMENT-REGISTRY.md](../../03-component-catalogue/phase-m2-component-specifications/03-component-specifications/99-registers/04-M2-3-UPDATED-DOCUMENT-REGISTRY.md) |

## Change History

| Version   | Date           | Author                                                        | Summary of Change                                                                                                                                                                                              | Approval Status |
| --------- | -------------- | ------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- |
| `0.1.0` | `2026-12-18` | FlowPilot Workflow Architect & Repository Automation Engineer | Authored complete FlowPilot v1.0.1 build, server, session key, React URL, and CLI runbook verified directly from `d:\learning\flowpilot` source, POMs, and runbooks (`DOC-000`, `DOC-802`, `DOC-903`). | `IN_REVIEW`   |

---

## 1. Inspected Repository & Artifact Facts

- **External Orchestrator:** `d:\learning\flowpilot` (`v1.0.1`, branch `dev`, Java 21 LTS + Apache Maven `3.9+` + Node.js `v22+`).
- **EVRA UI Workspace Target:** `d:\learning\evra-ui` (branch `dev/figma-design`, `tasks_dir: docs/06-figma-design/tasks`).
- **Prebuilt Binaries Observed on Disk:**
  - CLI Wrapper & JAR: `d:\learning\flowpilot\bin\flowpilot.cmd` -> `d:\learning\flowpilot\flowpilot-cli\target\flowpilot-cli-1.0.1.jar`
  - Dashboard REST/SSE Server JAR: `d:\learning\flowpilot\flowpilot-server\target\flowpilot-server-1.0.1.jar`
  - React Dashboard Bundle: `d:\learning\flowpilot\flowpilot-dashboard\dist\` (with `node_modules/` installed)
- **Important Task-Loader Note (`TaskManager.java`):** Placing this guide at `docs/06-figma-design/tasks/FLOWPILOT-BUILD-RUN-AND-CLI-GUIDE.md` does **not** interfere with FlowPilot task discovery because `TaskManager` only scans `phase-*/TASK-*.md` subdirectories (`phase-00/` through `phase-06/`). Never put non-`TASK-*.md` files inside `phase-00/`–`phase-06/`.

---

## 2. Quick Reference — Exact URLs & Session Key Flow

| Item                                  | Exact Value / Behavior (`d:\learning\flowpilot` Verified)                                                                                                  | Source                                                 |
| ------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------ |
| **React Dashboard Dev URL**     | **`http://127.0.0.1:5173`** (`http://localhost:5173` also allowed)                                                                                 | `flowpilot-dashboard/vite.config.ts`                 |
| **React Vite Preview URL**      | `http://127.0.0.1:4173` *(requires adding `http://127.0.0.1:4173` to `server.allowed_origins` for `PUT`/`POST` mutations)*                       | `DOC-903` Sec. `6`                                 |
| **Backend API Base URL**        | **`http://127.0.0.1:8080/api/v1`** *(or `/api/v1` via Vite dev proxy `/api` -> `http://127.0.0.1:8080`)*                                     | `FlowpilotServer.java:120`                           |
| **Session Key (One-Time Auto)** | Printed **once to server stdout** at startup when `server.bearer_token` is omitted: `Generated local bearer token (copy now, shown once): <TOKEN>` | `FlowpilotServer.java:127-130`                       |
| **Session Key (Static Config)** | Explicitly set `server.bearer_token` (plus optional `server.read_token`) inside a `server.yaml` file passed via `--config`                           | `ServerConfig.java:142-144`                          |
| **Session Storage Rule**        | Kept strictly in React in-memory state (`Authorization: Bearer <token>`); cleared on tab close or reload (`?token=` query params return `401`)         | `SecurityFilter.java:85-102`, `DOC-903` Sec. `4` |

---

## 3. Build Commands (`d:\learning\flowpilot`)

Run these inside **`d:\learning\flowpilot`** (only needed if rebuilding after Java/React changes; JARs and `dist/` already exist today):

### 3.1 Build Core CLI JAR (`flowpilot-cli`)

```powershell
cd d:\learning\flowpilot
mvn clean verify
# Or package CLI JAR directly:
mvn -pl flowpilot-cli -am package
```

Output artifact: `d:\learning\flowpilot\flowpilot-cli\target\flowpilot-cli-1.0.1.jar` (used automatically by `bin\flowpilot.cmd`).

### 3.2 Build Dashboard REST/SSE Server JAR (`flowpilot-server`)

`flowpilot-server` requires Maven profile **`-Pdashboard`**:

```powershell
cd d:\learning\flowpilot
mvn -Pdashboard clean verify
# Faster rebuild skipping tests:
# mvn -Pdashboard -pl flowpilot-server -am package -DskipTests
```

Output artifact: `d:\learning\flowpilot\flowpilot-server\target\flowpilot-server-1.0.1.jar`.

### 3.3 Build React Dashboard Frontend (`flowpilot-dashboard`)

```powershell
cd d:\learning\flowpilot\flowpilot-dashboard
npm install
npm run lint
npm run typecheck
npm test
npm run build
```

Output bundle: `d:\learning\flowpilot\flowpilot-dashboard\dist\`.

---

## 4. Run Backend Server, Obtain Session Key & Open React UI

### Option A — Quick Start with One-Time Generated Session Key (No `server.yaml`)

1. **Terminal 1 — Start `flowpilot-server` registering `evra-ui`:**
   ```powershell
   java -jar d:\learning\flowpilot\flowpilot-server\target\flowpilot-server-1.0.1.jar `
     --project evra-ui-figma-design=d:\learning\evra-ui `
     --host 127.0.0.1 `
     --port 8080
   ```
2. **Copy the Session Key from Terminal 1 stdout:**
   Look immediately for this line printed once at startup:
   ```text
   FLOWPILOT Dashboard Server started at http://127.0.0.1:8080/api/v1
   Registered projects: [evra-ui-figma-design]
   Generated local bearer token (copy now, shown once): <YOUR_SESSION_TOKEN>
   ```

   *(This auto-generated 256-bit Base64URL token is **never** written to logs or returned by API responses. If you restart the server without `server.yaml`, a fresh session token is printed.)*
3. **Terminal 2 — Start React Dashboard Dev Server:**
   ```powershell
   cd d:\learning\flowpilot\flowpilot-dashboard
   npm run dev
   ```
4. **Open React URL in Browser:**
   - Open **`http://127.0.0.1:5173`**
   - Open **Settings** (or the inline session connect prompt)
   - Set Backend URL: `http://127.0.0.1:8080/api/v1` (or `/api/v1` via Vite proxy)
   - Paste `<YOUR_SESSION_TOKEN>` and click **Connect Session**.

### Option B — Fixed Token via External `server.yaml`

Keep `server.yaml` **outside Git** (never commit secrets into `evra-ui`):

```yaml
server:
  host: 127.0.0.1
  port: 8080
  bearer_token: "replace-with-your-local-control-token"
  read_token: "replace-with-optional-read-only-token"
  allowed_origins:
    - http://127.0.0.1:8080
    - http://localhost:8080
    - http://127.0.0.1:5173
    - http://localhost:5173
    - http://127.0.0.1:4173

projects:
  - id: evra-ui-figma-design
    workspace: d:\learning\evra-ui
```

Start with `--config`:

```powershell
java -jar d:\learning\flowpilot\flowpilot-server\target\flowpilot-server-1.0.1.jar --config D:\path\to\server.yaml
```

Optional CLI flag overrides accepted by `FlowpilotServer`: `--config <path>`, `--project <id>=<workspacePath>` (repeatable), `--host <host>`, `--port <port>`.

### curl Verification Against the Server (PowerShell)

```powershell
$token = "<YOUR_SESSION_TOKEN>"
curl.exe -H "Authorization: Bearer $token" http://127.0.0.1:8080/api/v1/projects
```

*(Never pass `?token=` in the URL — `SecurityFilter.java:85` rejects it with `401 UNAUTHORIZED`.)*

---

## 5. Complete FlowPilot CLI Command Reference (`flowpilot v1.0.1`)

Invoke via `d:\learning\flowpilot\bin\flowpilot.cmd` from anywhere, always passing `--workspace d:\learning\evra-ui` (short flag `-w`).

### 5.1 Safe Read-Only & Initialization Validation Commands *(Authorized in Scopes `1`–`4`)*

| Command                          | Purpose & EVRA UI Invocation                                                                                                                                                                                                                                                                  | Mutates `state.db` / Executes Tasks? |
| -------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------- |
| **`--version` / `-V`** | `d:\learning\flowpilot\bin\flowpilot.cmd --version` — Prints `flowpilot 1.0.1`.                                                                                                                                                                                                          | **No**                           |
| **`--help` / `-h`**    | `d:\learning\flowpilot\bin\flowpilot.cmd --help` (or `<subcmd> --help`).                                                                                                                                                                                                                  | **No**                           |
| **`validate`**           | `d:\learning\flowpilot\bin\flowpilot.cmd validate --workspace d:\learning\evra-ui [--workflow .flowpilot/workflows/evra-design-sequential.yaml]` — Validates `.flowpilot/project.yaml`, `3` active rules, `27` tasks across `phase-00`–`06`, DAG acyclicity, and workflow YAML. | **No**                           |
| **`plan`**               | `d:\learning\flowpilot\bin\flowpilot.cmd plan --workspace d:\learning\evra-ui [--workflow <path>] [--json]` — Prints topologically sorted `1..27` schedule and shows `REQUIRED` vs `AUTO` approval gates.                                                                            | **No**                           |
| **`status`**             | `d:\learning\flowpilot\bin\flowpilot.cmd status --workspace d:\learning\evra-ui [--db <relPath>] [--run <runId>] [--json]` — Queries SQLite if present; prints `No workflow runs recorded yet.` when `state.db` does not exist.                                                        | **No**                           |
| **`verify`**             | `d:\learning\flowpilot\bin\flowpilot.cmd verify --workspace d:\learning\evra-ui [--task TASK-10XX] [--attempt 1] [--timeout-seconds 120]` — Standalone check of `# Expected Files` + allowlisted `# Verification Commands`.                                                            | Runs `# Verification Commands` only  |
| **`report`**             | `d:\learning\flowpilot\bin\flowpilot.cmd report --workspace d:\learning\evra-ui [--run <runId>] --format markdown\|json [--out <path>] [--allow-external-out]` — Exports Markdown/JSON run report after a run exists in `state.db`.                                                       | Reads SQLite                           |

### 5.2 Workflow Execution, Approval & Control Commands *(Gated — `Scope 5` / `Scope 6` Currently `NOT AUTHORIZED`)*

> [!CAUTION]
> **`DEC-FP-005` Scopes `5` (`TASK-1001`) and `6` (`TASK-1002`–`1026`) remain `NOT AUTHORIZED`.** Do not invoke `run`, `approve`, or `resume` against `d:\learning\evra-ui` until Maintainer `Ezhil` issues explicit task-execution authorization. Notice also: do **not** run `flowpilot init --force` on `evra-ui`, as it would overwrite the custom EVRA `.flowpilot/` rules, templates, and workflow.

| Command                                      | Exact CLI Syntax                                                                                                                                                                                                                                                                | Behavior                                                                                                                                                                      |
| -------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **`init`** *(already custom-done)* | `flowpilot init --workspace <dir> [--project-id <id>] [--project-name <name>] [--mode MANUAL\|AUTOMATIC\|HYBRID] [--force]`                                                                                                                                                     | Scaffolds generic starter config/rules/templates. Avoid running `--force` on initialized `evra-ui`.                                                                       |
| **`run`**                            | `flowpilot run --workspace d:\learning\evra-ui [--workflow .flowpilot/workflows/evra-design-sequential.yaml] [--mode MANUAL\|AUTOMATIC\|HYBRID] [--adapter antigravity-cli\|mock] [--from-task TASK-1000] [--run <runId>] [--owner <ownerId>] [--db <path>] [--non-interactive]` | Starts sequential DAG execution in `.flowpilot/state.db`. Pauses with exit code `3` at `MANUAL` / `HIGH` `HYBRID` / `PHASE-05` gates under `--non-interactive`. |
| **`approve`**                        | `flowpilot approve --workspace d:\learning\evra-ui --run <runId> --task <TASK-10XX> [--by "Ezhil"] [--comment "<note>"] [--db <path>]`                                                                                                                                        | Records operator approval (`PRE_APPROVED`) in SQLite for a gated task.                                                                                                      |
| **`pause`**                          | `flowpilot pause --workspace d:\learning\evra-ui --run <runId> [--db <path>]`                                                                                                                                                                                                 | Requests graceful pause while preserving SQLite checkpoint.                                                                                                                   |
| **`resume`**                         | `flowpilot resume --workspace d:\learning\evra-ui --run <runId> [--workflow <yaml>] [--adapter <id>] [--owner <ownerId>] [--force-claim] [--reset-retries] [--note "<text>"] [--non-interactive] [--db <path>]`                                                               | Resumes paused/intervened workflow cleanly from checkpoint, skipping already-`COMPLETED` tasks.                                                                             |
| **`stop`**                           | `flowpilot stop --workspace d:\learning\evra-ui --run <runId> [--db <path>]`                                                                                                                                                                                                  | Safely stops active run, releases lease, preserves history.                                                                                                                   |

### 5.3 FlowPilot Standardized CLI Exit Codes

| Exit Code | Constant                      | Meaning                                                                                    |
| --------- | ----------------------------- | ------------------------------------------------------------------------------------------ |
| `0`     | `ExitCode.OK`               | Validation/command/workflow succeeded                                                      |
| `1`     | `ExitCode.FAILURE`          | Verification, security policy, runtime, or lease conflict failure                          |
| `2`     | `ExitCode.CONFIG_ERROR`     | CLI flag, configuration YAML, state transition, or DAG error                               |
| `3`     | `ExitCode.PAUSED_FOR_INPUT` | Paused awaiting explicit Maintainer approval (`flowpilot approve`) or human intervention |

### 5.4 Workspace Initialization Validators (`scripts/`)

```powershell
python d:\learning\evra-ui\scripts\verify_flowpilot_project.py --workspace d:\learning\evra-ui
python d:\learning\evra-ui\scripts\verify_flowpilot_workflow.py --workspace d:\learning\evra-ui
python d:\learning\evra-ui\scripts\verify_flowpilot_tasks.py --workspace d:\learning\evra-ui
python d:\learning\evra-ui\scripts\verify_flowpilot_initialization.py --workspace d:\learning\evra-ui --flowpilot-repo d:\learning\flowpilot
```
