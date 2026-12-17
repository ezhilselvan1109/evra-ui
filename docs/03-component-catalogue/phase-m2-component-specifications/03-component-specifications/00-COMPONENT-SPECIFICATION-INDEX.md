# Phase 04 M2.3 — Central Component Specification Index (`EVRA-COMP-001`–`155`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-550` |
| **Title** | Phase 04 M2.3 — Central Component Specification Index (`EVRA-COMP-001`–`155`) |
| **Version** | `1.2.0` *(Enhanced v0.3.0 Engineering + Component Design)* |
| **Status** | `READY_FOR_REVIEW` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Specification Governance Lead |
| **Reviewer** | `Ezhil` *(Maintainer Review Gate)* |
| **Purpose** | Single-point navigation index linking all `155` individual component specifications (`EVRA-COMP-001`–`155`, `EVRA-DOC-395`–`549`) back to frozen Phase 03 baseline `EVRA-DOC-368`. |
| **Scope** | Complete `155`-component catalogue across `8` taxonomy domains; excludes `9` parent-owned subcomponents (`EVRA-DOC-370`), `26` merged aliases, `10` retired names (`EVRA-DOC-369`), `6` deferred suites, and `ProductCard` (`OUT_OF_SCOPE`). |
| **Related Documents** | [01-M2-3-SPECIFICATION-GOVERNANCE-OVERVIEW.md](./00-governance/01-M2-3-SPECIFICATION-GOVERNANCE-OVERVIEW.md), [01-SPECIFICATION-DEPENDENCY-REGISTER.md](./99-registers/01-SPECIFICATION-DEPENDENCY-REGISTER.md), [02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md](./99-registers/02-M2-3-REQUIREMENTS-TRACEABILITY-MATRIX.md) |

---

## 1. Frozen Distribution Parity Verification (`EVRA-DOC-368`)

* **Total Linked Specifications:** `155 / 155` (`0` missing, `0` orphaned files).
* **Architecture Classification (`ADR-003`):** `STYLED_ONLY` = `35`, `STYLED_WITH_BASIC_BEHAVIOR` = `33`, `HEADLESS_AND_STYLED` = `87`.
* **Platform Coverage (`EVRA-DOC-151`):** `SHARED_CONTRACT_WEB_NATIVE` = `136`, `WEB_PRIMARY_NATIVE_ADAPTED` = `15`, `WEB_ONLY` = `4`, `NATIVE_ONLY` = `0`.

| Domain Slug | Taxonomy Scope | Component Count | Directory Link |
|---|---|---:|---|
| `01-foundation` | 01 — Foundation (`CAT-001`–`006`) | `18` | `./01-foundation/` |
| `02-forms` | 02 — Forms (`CAT-007`–`014`) | `34` | `./02-forms/` |
| `03-navigation` | 03 — Navigation (`CAT-015`–`017`) | `11` | `./03-navigation/` |
| `04-data-display` | 04 — Data Display (`CAT-018`–`023`) | `24` | `./04-data-display/` |
| `05-feedback` | 05 — Feedback (`CAT-024`–`029`) | `14` | `./05-feedback/` |
| `06-advanced-layout` | 06 — Advanced Layout (`CAT-030`–`035`) | `13` | `./06-advanced-layout/` |
| `07-specialized` | 07 — Specialized (`CAT-036`–`043`) | `18` | `./07-specialized/` |
| `08-infrastructure` | 08 — Infrastructure (`CAT-044`–`050`) | `23` | `./08-infrastructure/` |

---

## 2. Master `155`-Component Specification Directory (`EVRA-COMP-001`–`155`)

| Comp ID | Specification File Link | Document ID | `CAT-ID` | Domain | `ADR-003` Tier | `DOC-151` Platform | Complexity (`PROPOSED`) | Spec Version | Spec Status |
|---|---|---|---|---|---|---|---|---|---|
| `EVRA-COMP-001` | [Box](./01-foundation/EVRA-COMP-001-box.md) | `EVRA-DOC-395` | `CAT-001` | `01-foundation` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `C1` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-002` | [Stack](./01-foundation/EVRA-COMP-002-stack.md) | `EVRA-DOC-396` | `CAT-001` | `01-foundation` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `C1` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-003` | [Flex](./01-foundation/EVRA-COMP-003-flex.md) | `EVRA-DOC-397` | `CAT-001` | `01-foundation` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `C1` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-004` | [Spacer](./01-foundation/EVRA-COMP-004-spacer.md) | `EVRA-DOC-398` | `CAT-001` | `01-foundation` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `C1` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-005` | [AspectRatio](./01-foundation/EVRA-COMP-005-aspect-ratio.md) | `EVRA-DOC-399` | `CAT-001` | `01-foundation` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `C1` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-006` | [Typography](./01-foundation/EVRA-COMP-006-typography.md) | `EVRA-DOC-400` | `CAT-002` | `01-foundation` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `C1` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-007` | [Heading](./01-foundation/EVRA-COMP-007-heading.md) | `EVRA-DOC-401` | `CAT-002` | `01-foundation` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `C1` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-008` | [InlineCode](./01-foundation/EVRA-COMP-008-inline-code.md) | `EVRA-DOC-402` | `CAT-002` | `01-foundation` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `C1` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-009` | [Blockquote](./01-foundation/EVRA-COMP-009-blockquote.md) | `EVRA-DOC-403` | `CAT-002` | `01-foundation` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `C1` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-010` | [HighlightText](./01-foundation/EVRA-COMP-010-highlight-text.md) | `EVRA-DOC-404` | `CAT-002` | `01-foundation` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `C1` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-011` | [Button](./01-foundation/EVRA-COMP-011-button.md) | `EVRA-DOC-405` | `CAT-003` | `01-foundation` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `C2` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-012` | [IconButton](./01-foundation/EVRA-COMP-012-icon-button.md) | `EVRA-DOC-406` | `CAT-003` | `01-foundation` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `C2` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-013` | [ToggleButton](./01-foundation/EVRA-COMP-013-toggle-button.md) | `EVRA-DOC-407` | `CAT-003` | `01-foundation` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `C2` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-014` | [ButtonGroup](./01-foundation/EVRA-COMP-014-button-group.md) | `EVRA-DOC-408` | `CAT-003` | `01-foundation` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `C2` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-015` | [SplitButton](./01-foundation/EVRA-COMP-015-split-button.md) | `EVRA-DOC-409` | `CAT-003` | `01-foundation` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-016` | [Icon](./01-foundation/EVRA-COMP-016-icon.md) | `EVRA-DOC-410` | `CAT-004` | `01-foundation` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `C1` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-017` | [Divider](./01-foundation/EVRA-COMP-017-divider.md) | `EVRA-DOC-411` | `CAT-005` | `01-foundation` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `C1` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-018` | [Surface](./01-foundation/EVRA-COMP-018-surface.md) | `EVRA-DOC-412` | `CAT-006` | `01-foundation` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `C1` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-019` | [Form](./02-forms/EVRA-COMP-019-form.md) | `EVRA-DOC-413` | `CAT-007` | `02-forms` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `C2` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-020` | [FormField](./02-forms/EVRA-COMP-020-form-field.md) | `EVRA-DOC-414` | `CAT-007` | `02-forms` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-021` | [FormLabel](./02-forms/EVRA-COMP-021-form-label.md) | `EVRA-DOC-415` | `CAT-007` | `02-forms` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `C1` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-022` | [FormHelperText](./02-forms/EVRA-COMP-022-form-helper-text.md) | `EVRA-DOC-416` | `CAT-007` | `02-forms` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `C1` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-023` | [FormErrorMessage](./02-forms/EVRA-COMP-023-form-error-message.md) | `EVRA-DOC-417` | `CAT-007` | `02-forms` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `C1` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-024` | [Fieldset](./02-forms/EVRA-COMP-024-fieldset.md) | `EVRA-DOC-418` | `CAT-007` | `02-forms` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `C1` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-025` | [Input](./02-forms/EVRA-COMP-025-input.md) | `EVRA-DOC-419` | `CAT-008` | `02-forms` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `C2` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-026` | [TextField](./02-forms/EVRA-COMP-026-text-field.md) | `EVRA-DOC-420` | `CAT-008` | `02-forms` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `C2` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-027` | [Textarea](./02-forms/EVRA-COMP-027-textarea.md) | `EVRA-DOC-421` | `CAT-008` | `02-forms` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `C2` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-028` | [PasswordInput](./02-forms/EVRA-COMP-028-password-input.md) | `EVRA-DOC-422` | `CAT-008` | `02-forms` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `C2` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-029` | [SearchInput](./02-forms/EVRA-COMP-029-search-input.md) | `EVRA-DOC-423` | `CAT-008` | `02-forms` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `C2` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-030` | [MaskedInput](./02-forms/EVRA-COMP-030-masked-input.md) | `EVRA-DOC-424` | `CAT-008` | `02-forms` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-031` | [NumberInput](./02-forms/EVRA-COMP-031-number-input.md) | `EVRA-DOC-425` | `CAT-009` | `02-forms` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-032` | [Slider](./02-forms/EVRA-COMP-032-slider.md) | `EVRA-DOC-426` | `CAT-009` | `02-forms` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-033` | [Rating](./02-forms/EVRA-COMP-033-rating.md) | `EVRA-DOC-427` | `CAT-009` | `02-forms` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C3` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-034` | [Checkbox](./02-forms/EVRA-COMP-034-checkbox.md) | `EVRA-DOC-428` | `CAT-010` | `02-forms` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C3` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-035` | [CheckboxGroup](./02-forms/EVRA-COMP-035-checkbox-group.md) | `EVRA-DOC-429` | `CAT-010` | `02-forms` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-036` | [Radio](./02-forms/EVRA-COMP-036-radio.md) | `EVRA-DOC-430` | `CAT-010` | `02-forms` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C3` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-037` | [RadioGroup](./02-forms/EVRA-COMP-037-radio-group.md) | `EVRA-DOC-431` | `CAT-010` | `02-forms` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-038` | [Switch](./02-forms/EVRA-COMP-038-switch.md) | `EVRA-DOC-432` | `CAT-010` | `02-forms` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C3` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-039` | [Select](./02-forms/EVRA-COMP-039-select.md) | `EVRA-DOC-433` | `CAT-011` | `02-forms` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C5` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-040` | [Option](./02-forms/EVRA-COMP-040-option.md) | `EVRA-DOC-434` | `CAT-011` | `02-forms` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C3` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-041` | [Autocomplete](./02-forms/EVRA-COMP-041-autocomplete.md) | `EVRA-DOC-435` | `CAT-011` | `02-forms` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C5` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-042` | [Combobox](./02-forms/EVRA-COMP-042-combobox.md) | `EVRA-DOC-436` | `CAT-011` | `02-forms` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C5` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-043` | [DatePicker](./02-forms/EVRA-COMP-043-date-picker.md) | `EVRA-DOC-437` | `CAT-012` | `02-forms` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C5` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-044` | [DateRangePicker](./02-forms/EVRA-COMP-044-date-range-picker.md) | `EVRA-DOC-438` | `CAT-012` | `02-forms` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C5` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-045` | [TimePicker](./02-forms/EVRA-COMP-045-time-picker.md) | `EVRA-DOC-439` | `CAT-012` | `02-forms` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C5` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-046` | [DateTimePicker](./02-forms/EVRA-COMP-046-date-time-picker.md) | `EVRA-DOC-440` | `CAT-012` | `02-forms` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C5` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-047` | [DateField](./02-forms/EVRA-COMP-047-date-field.md) | `EVRA-DOC-441` | `CAT-012` | `02-forms` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-048` | [FileUpload](./02-forms/EVRA-COMP-048-file-upload.md) | `EVRA-DOC-442` | `CAT-013` | `02-forms` | `HEADLESS_AND_STYLED` | `WEB_PRIMARY_NATIVE_ADAPTED` | `C5` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-049` | [Dropzone](./02-forms/EVRA-COMP-049-dropzone.md) | `EVRA-DOC-443` | `CAT-013` | `02-forms` | `HEADLESS_AND_STYLED` | `WEB_PRIMARY_NATIVE_ADAPTED` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-050` | [PinInput](./02-forms/EVRA-COMP-050-pin-input.md) | `EVRA-DOC-444` | `CAT-014` | `02-forms` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-051` | [TagInput](./02-forms/EVRA-COMP-051-tag-input.md) | `EVRA-DOC-445` | `CAT-014` | `02-forms` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-052` | [ColorInput](./02-forms/EVRA-COMP-052-color-input.md) | `EVRA-DOC-446` | `CAT-014` | `02-forms` | `HEADLESS_AND_STYLED` | `WEB_PRIMARY_NATIVE_ADAPTED` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-053` | [Link](./03-navigation/EVRA-COMP-053-link.md) | `EVRA-DOC-447` | `CAT-015` | `03-navigation` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `C2` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-054` | [NavBar](./03-navigation/EVRA-COMP-054-nav-bar.md) | `EVRA-DOC-448` | `CAT-015` | `03-navigation` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-055` | [NavRail](./03-navigation/EVRA-COMP-055-nav-rail.md) | `EVRA-DOC-449` | `CAT-015` | `03-navigation` | `HEADLESS_AND_STYLED` | `WEB_PRIMARY_NATIVE_ADAPTED` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-056` | [BottomNavBar](./03-navigation/EVRA-COMP-056-bottom-nav-bar.md) | `EVRA-DOC-450` | `CAT-015` | `03-navigation` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-057` | [Tabs](./03-navigation/EVRA-COMP-057-tabs.md) | `EVRA-DOC-451` | `CAT-016` | `03-navigation` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-058` | [SegmentedControl](./03-navigation/EVRA-COMP-058-segmented-control.md) | `EVRA-DOC-452` | `CAT-016` | `03-navigation` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C3` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-059` | [Breadcrumbs](./03-navigation/EVRA-COMP-059-breadcrumbs.md) | `EVRA-DOC-453` | `CAT-016` | `03-navigation` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `C2` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-060` | [Stepper](./03-navigation/EVRA-COMP-060-stepper.md) | `EVRA-DOC-454` | `CAT-016` | `03-navigation` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C3` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-061` | [Menu](./03-navigation/EVRA-COMP-061-menu.md) | `EVRA-DOC-455` | `CAT-017` | `03-navigation` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C5` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-062` | [ContextMenu](./03-navigation/EVRA-COMP-062-context-menu.md) | `EVRA-DOC-456` | `CAT-017` | `03-navigation` | `HEADLESS_AND_STYLED` | `WEB_PRIMARY_NATIVE_ADAPTED` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-063` | [Pagination](./03-navigation/EVRA-COMP-063-pagination.md) | `EVRA-DOC-457` | `CAT-017` | `03-navigation` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-064` | [Avatar](./04-data-display/EVRA-COMP-064-avatar.md) | `EVRA-DOC-458` | `CAT-018` | `04-data-display` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `C2` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-065` | [AvatarGroup](./04-data-display/EVRA-COMP-065-avatar-group.md) | `EVRA-DOC-459` | `CAT-018` | `04-data-display` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `C1` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-066` | [Badge](./04-data-display/EVRA-COMP-066-badge.md) | `EVRA-DOC-460` | `CAT-018` | `04-data-display` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `C1` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-067` | [Tag](./04-data-display/EVRA-COMP-067-tag.md) | `EVRA-DOC-461` | `CAT-018` | `04-data-display` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `C2` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-068` | [Chip](./04-data-display/EVRA-COMP-068-chip.md) | `EVRA-DOC-462` | `CAT-018` | `04-data-display` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `C2` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-069` | [Card](./04-data-display/EVRA-COMP-069-card.md) | `EVRA-DOC-463` | `CAT-019` | `04-data-display` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `C1` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-070` | [StatCard](./04-data-display/EVRA-COMP-070-stat-card.md) | `EVRA-DOC-464` | `CAT-019` | `04-data-display` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `C1` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-071` | [Accordion](./04-data-display/EVRA-COMP-071-accordion.md) | `EVRA-DOC-465` | `CAT-019` | `04-data-display` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-072` | [Collapsible](./04-data-display/EVRA-COMP-072-collapsible.md) | `EVRA-DOC-466` | `CAT-019` | `04-data-display` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C3` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-073` | [List](./04-data-display/EVRA-COMP-073-list.md) | `EVRA-DOC-467` | `CAT-020` | `04-data-display` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `C1` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-074` | [DescriptionList](./04-data-display/EVRA-COMP-074-description-list.md) | `EVRA-DOC-468` | `CAT-020` | `04-data-display` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `C1` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-075` | [TreeView](./04-data-display/EVRA-COMP-075-tree-view.md) | `EVRA-DOC-469` | `CAT-020` | `04-data-display` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C5` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-076` | [Timeline](./04-data-display/EVRA-COMP-076-timeline.md) | `EVRA-DOC-470` | `CAT-020` | `04-data-display` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `C1` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-077` | [Table](./04-data-display/EVRA-COMP-077-table.md) | `EVRA-DOC-471` | `CAT-021` | `04-data-display` | `STYLED_ONLY` | `WEB_PRIMARY_NATIVE_ADAPTED` | `C1` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-078` | [DataTable](./04-data-display/EVRA-COMP-078-data-table.md) | `EVRA-DOC-472` | `CAT-021` | `04-data-display` | `HEADLESS_AND_STYLED` | `WEB_PRIMARY_NATIVE_ADAPTED` | `C5` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-079` | [Image](./04-data-display/EVRA-COMP-079-image.md) | `EVRA-DOC-473` | `CAT-022` | `04-data-display` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `C2` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-080` | [Carousel](./04-data-display/EVRA-COMP-080-carousel.md) | `EVRA-DOC-474` | `CAT-022` | `04-data-display` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-081` | [ImageGallery](./04-data-display/EVRA-COMP-081-image-gallery.md) | `EVRA-DOC-475` | `CAT-022` | `04-data-display` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-082` | [ChartContainer](./04-data-display/EVRA-COMP-082-chart-container.md) | `EVRA-DOC-476` | `CAT-023` | `04-data-display` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C5` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-083` | [BarChart](./04-data-display/EVRA-COMP-083-bar-chart.md) | `EVRA-DOC-477` | `CAT-023` | `04-data-display` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-084` | [LineChart](./04-data-display/EVRA-COMP-084-line-chart.md) | `EVRA-DOC-478` | `CAT-023` | `04-data-display` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-085` | [AreaChart](./04-data-display/EVRA-COMP-085-area-chart.md) | `EVRA-DOC-479` | `CAT-023` | `04-data-display` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-086` | [PieChart](./04-data-display/EVRA-COMP-086-pie-chart.md) | `EVRA-DOC-480` | `CAT-023` | `04-data-display` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-087` | [Sparkline](./04-data-display/EVRA-COMP-087-sparkline.md) | `EVRA-DOC-481` | `CAT-023` | `04-data-display` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `C1` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-088` | [Alert](./05-feedback/EVRA-COMP-088-alert.md) | `EVRA-DOC-482` | `CAT-024` | `05-feedback` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `C2` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-089` | [Banner](./05-feedback/EVRA-COMP-089-banner.md) | `EVRA-DOC-483` | `CAT-024` | `05-feedback` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `C2` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-090` | [Toast](./05-feedback/EVRA-COMP-090-toast.md) | `EVRA-DOC-484` | `CAT-025` | `05-feedback` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-091` | [ToastProvider](./05-feedback/EVRA-COMP-091-toast-provider.md) | `EVRA-DOC-485` | `CAT-025` | `05-feedback` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-092` | [Spinner](./05-feedback/EVRA-COMP-092-spinner.md) | `EVRA-DOC-486` | `CAT-026` | `05-feedback` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `C2` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-093` | [Progress](./05-feedback/EVRA-COMP-093-progress.md) | `EVRA-DOC-487` | `CAT-026` | `05-feedback` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `C2` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-094` | [Skeleton](./05-feedback/EVRA-COMP-094-skeleton.md) | `EVRA-DOC-488` | `CAT-026` | `05-feedback` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `C1` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-095` | [LoadingOverlay](./05-feedback/EVRA-COMP-095-loading-overlay.md) | `EVRA-DOC-489` | `CAT-026` | `05-feedback` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `C2` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-096` | [Dialog](./05-feedback/EVRA-COMP-096-dialog.md) | `EVRA-DOC-490` | `CAT-027` | `05-feedback` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C5` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-097` | [AlertDialog](./05-feedback/EVRA-COMP-097-alert-dialog.md) | `EVRA-DOC-491` | `CAT-027` | `05-feedback` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-098` | [Tooltip](./05-feedback/EVRA-COMP-098-tooltip.md) | `EVRA-DOC-492` | `CAT-028` | `05-feedback` | `HEADLESS_AND_STYLED` | `WEB_PRIMARY_NATIVE_ADAPTED` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-099` | [Popover](./05-feedback/EVRA-COMP-099-popover.md) | `EVRA-DOC-493` | `CAT-028` | `05-feedback` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-100` | [EmptyState](./05-feedback/EVRA-COMP-100-empty-state.md) | `EVRA-DOC-494` | `CAT-029` | `05-feedback` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `C1` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-101` | [ErrorFallback](./05-feedback/EVRA-COMP-101-error-fallback.md) | `EVRA-DOC-495` | `CAT-029` | `05-feedback` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `C2` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-102` | [AppShell](./06-advanced-layout/EVRA-COMP-102-app-shell.md) | `EVRA-DOC-496` | `CAT-030` | `06-advanced-layout` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-103` | [Grid](./06-advanced-layout/EVRA-COMP-103-grid.md) | `EVRA-DOC-497` | `CAT-031` | `06-advanced-layout` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `C1` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-104` | [MasonryGrid](./06-advanced-layout/EVRA-COMP-104-masonry-grid.md) | `EVRA-DOC-498` | `CAT-031` | `06-advanced-layout` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-105` | [SplitPane](./06-advanced-layout/EVRA-COMP-105-split-pane.md) | `EVRA-DOC-499` | `CAT-032` | `06-advanced-layout` | `HEADLESS_AND_STYLED` | `WEB_PRIMARY_NATIVE_ADAPTED` | `C5` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-106` | [Drawer](./06-advanced-layout/EVRA-COMP-106-drawer.md) | `EVRA-DOC-500` | `CAT-033` | `06-advanced-layout` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-107` | [BottomSheet](./06-advanced-layout/EVRA-COMP-107-bottom-sheet.md) | `EVRA-DOC-501` | `CAT-033` | `06-advanced-layout` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-108` | [ActionSheet](./06-advanced-layout/EVRA-COMP-108-action-sheet.md) | `EVRA-DOC-502` | `CAT-033` | `06-advanced-layout` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-109` | [ScrollArea](./06-advanced-layout/EVRA-COMP-109-scroll-area.md) | `EVRA-DOC-503` | `CAT-034` | `06-advanced-layout` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C3` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-110` | [VirtualList](./06-advanced-layout/EVRA-COMP-110-virtual-list.md) | `EVRA-DOC-504` | `CAT-034` | `06-advanced-layout` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C5` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-111` | [StickyHeaderSection](./06-advanced-layout/EVRA-COMP-111-sticky-header-section.md) | `EVRA-DOC-505` | `CAT-034` | `06-advanced-layout` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `C2` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-112` | [Container](./06-advanced-layout/EVRA-COMP-112-container.md) | `EVRA-DOC-506` | `CAT-035` | `06-advanced-layout` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `C1` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-113` | [SafeAreaContainer](./06-advanced-layout/EVRA-COMP-113-safe-area-container.md) | `EVRA-DOC-507` | `CAT-035` | `06-advanced-layout` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `C1` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-114` | [MasterDetailLayout](./06-advanced-layout/EVRA-COMP-114-master-detail-layout.md) | `EVRA-DOC-508` | `CAT-035` | `06-advanced-layout` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-115` | [Calendar](./07-specialized/EVRA-COMP-115-calendar.md) | `EVRA-DOC-509` | `CAT-036` | `07-specialized` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C5` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-116` | [TimeClock](./07-specialized/EVRA-COMP-116-time-clock.md) | `EVRA-DOC-510` | `CAT-036` | `07-specialized` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-117` | [EventCalendar](./07-specialized/EVRA-COMP-117-event-calendar.md) | `EVRA-DOC-511` | `CAT-037` | `07-specialized` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C5` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-118` | [TimeSlotPicker](./07-specialized/EVRA-COMP-118-time-slot-picker.md) | `EVRA-DOC-512` | `CAT-037` | `07-specialized` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-119` | [CommandPalette](./07-specialized/EVRA-COMP-119-command-palette.md) | `EVRA-DOC-513` | `CAT-038` | `07-specialized` | `HEADLESS_AND_STYLED` | `WEB_PRIMARY_NATIVE_ADAPTED` | `C5` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-120` | [Kbd](./07-specialized/EVRA-COMP-120-kbd.md) | `EVRA-DOC-514` | `CAT-038` | `07-specialized` | `STYLED_ONLY` | `WEB_ONLY` | `C1` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-121` | [MarkdownEditor](./07-specialized/EVRA-COMP-121-markdown-editor.md) | `EVRA-DOC-515` | `CAT-039` | `07-specialized` | `HEADLESS_AND_STYLED` | `WEB_PRIMARY_NATIVE_ADAPTED` | `C5` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-122` | [MarkdownRenderer](./07-specialized/EVRA-COMP-122-markdown-renderer.md) | `EVRA-DOC-516` | `CAT-039` | `07-specialized` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `C1` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-123` | [CodeBlock](./07-specialized/EVRA-COMP-123-code-block.md) | `EVRA-DOC-517` | `CAT-040` | `07-specialized` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `C2` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-124` | [DiffViewer](./07-specialized/EVRA-COMP-124-diff-viewer.md) | `EVRA-DOC-518` | `CAT-040` | `07-specialized` | `HEADLESS_AND_STYLED` | `WEB_PRIMARY_NATIVE_ADAPTED` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-125` | [JsonInspector](./07-specialized/EVRA-COMP-125-json-inspector.md) | `EVRA-DOC-519` | `CAT-040` | `07-specialized` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-126` | [SortableList](./07-specialized/EVRA-COMP-126-sortable-list.md) | `EVRA-DOC-520` | `CAT-041` | `07-specialized` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C5` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-127` | [FilterBar](./07-specialized/EVRA-COMP-127-filter-bar.md) | `EVRA-DOC-521` | `CAT-042` | `07-specialized` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-128` | [FacetedFilterGroup](./07-specialized/EVRA-COMP-128-faceted-filter-group.md) | `EVRA-DOC-522` | `CAT-042` | `07-specialized` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-129` | [SortSelector](./07-specialized/EVRA-COMP-129-sort-selector.md) | `EVRA-DOC-523` | `CAT-042` | `07-specialized` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C3` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-130` | [Tour](./07-specialized/EVRA-COMP-130-tour.md) | `EVRA-DOC-524` | `CAT-043` | `07-specialized` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C5` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-131` | [OnboardingChecklist](./07-specialized/EVRA-COMP-131-onboarding-checklist.md) | `EVRA-DOC-525` | `CAT-043` | `07-specialized` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `C2` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-132` | [FeatureBeacon](./07-specialized/EVRA-COMP-132-feature-beacon.md) | `EVRA-DOC-526` | `CAT-043` | `07-specialized` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `C1` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-133` | [ThemeProvider](./08-infrastructure/EVRA-COMP-133-theme-provider.md) | `EVRA-DOC-527` | `CAT-044` | `08-infrastructure` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C5` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-134` | [EvraProvider](./08-infrastructure/EVRA-COMP-134-evra-provider.md) | `EVRA-DOC-528` | `CAT-044` | `08-infrastructure` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-135` | [DirectionProvider](./08-infrastructure/EVRA-COMP-135-direction-provider.md) | `EVRA-DOC-529` | `CAT-044` | `08-infrastructure` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C3` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-136` | [ReducedMotionProvider](./08-infrastructure/EVRA-COMP-136-reduced-motion-provider.md) | `EVRA-DOC-530` | `CAT-044` | `08-infrastructure` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C3` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-137` | [Portal](./08-infrastructure/EVRA-COMP-137-portal.md) | `EVRA-DOC-531` | `CAT-045` | `08-infrastructure` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-138` | [PortalHost](./08-infrastructure/EVRA-COMP-138-portal-host.md) | `EVRA-DOC-532` | `CAT-045` | `08-infrastructure` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-139` | [Overlay](./08-infrastructure/EVRA-COMP-139-overlay.md) | `EVRA-DOC-533` | `CAT-045` | `08-infrastructure` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `C2` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-140` | [FocusScope](./08-infrastructure/EVRA-COMP-140-focus-scope.md) | `EVRA-DOC-534` | `CAT-046` | `08-infrastructure` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C5` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-141` | [RovingFocusGroup](./08-infrastructure/EVRA-COMP-141-roving-focus-group.md) | `EVRA-DOC-535` | `CAT-046` | `08-infrastructure` | `HEADLESS_AND_STYLED` | `WEB_PRIMARY_NATIVE_ADAPTED` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-142` | [DismissableLayer](./08-infrastructure/EVRA-COMP-142-dismissable-layer.md) | `EVRA-DOC-536` | `CAT-046` | `08-infrastructure` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C5` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-143` | [ScrollLock](./08-infrastructure/EVRA-COMP-143-scroll-lock.md) | `EVRA-DOC-537` | `CAT-046` | `08-infrastructure` | `HEADLESS_AND_STYLED` | `WEB_PRIMARY_NATIVE_ADAPTED` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-144` | [VisuallyHidden](./08-infrastructure/EVRA-COMP-144-visually-hidden.md) | `EVRA-DOC-538` | `CAT-047` | `08-infrastructure` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `C1` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-145` | [LiveRegion](./08-infrastructure/EVRA-COMP-145-live-region.md) | `EVRA-DOC-539` | `CAT-047` | `08-infrastructure` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C3` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-146` | [SkipLink](./08-infrastructure/EVRA-COMP-146-skip-link.md) | `EVRA-DOC-540` | `CAT-047` | `08-infrastructure` | `STYLED_WITH_BASIC_BEHAVIOR` | `WEB_ONLY` | `C2` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-147` | [FloatingAnchor](./08-infrastructure/EVRA-COMP-147-floating-anchor.md) | `EVRA-DOC-541` | `CAT-048` | `08-infrastructure` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-148` | [Positioner](./08-infrastructure/EVRA-COMP-148-positioner.md) | `EVRA-DOC-542` | `CAT-048` | `08-infrastructure` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C5` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-149` | [ClientOnly](./08-infrastructure/EVRA-COMP-149-client-only.md) | `EVRA-DOC-543` | `CAT-049` | `08-infrastructure` | `STYLED_WITH_BASIC_BEHAVIOR` | `WEB_ONLY` | `C2` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-150` | [ErrorBoundary](./08-infrastructure/EVRA-COMP-150-error-boundary.md) | `EVRA-DOC-544` | `CAT-049` | `08-infrastructure` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C4` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-151` | [ThemeInitScript](./08-infrastructure/EVRA-COMP-151-theme-init-script.md) | `EVRA-DOC-545` | `CAT-049` | `08-infrastructure` | `STYLED_WITH_BASIC_BEHAVIOR` | `WEB_ONLY` | `C2` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-152` | [BreakpointShow](./08-infrastructure/EVRA-COMP-152-breakpoint-show.md) | `EVRA-DOC-546` | `CAT-050` | `08-infrastructure` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `C2` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-153` | [ResizeObserverBox](./08-infrastructure/EVRA-COMP-153-resize-observer-box.md) | `EVRA-DOC-547` | `CAT-050` | `08-infrastructure` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `C3` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-154` | [ViewportSentinel](./08-infrastructure/EVRA-COMP-154-viewport-sentinel.md) | `EVRA-DOC-548` | `CAT-050` | `08-infrastructure` | `HEADLESS_AND_STYLED` | `WEB_PRIMARY_NATIVE_ADAPTED` | `C3` | `0.3.0` | `READY_FOR_REVIEW` |
| `EVRA-COMP-155` | [OutsidePressDetector](./08-infrastructure/EVRA-COMP-155-outside-press-detector.md) | `EVRA-DOC-549` | `CAT-050` | `08-infrastructure` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `C2` | `0.3.0` | `READY_FOR_REVIEW` |
