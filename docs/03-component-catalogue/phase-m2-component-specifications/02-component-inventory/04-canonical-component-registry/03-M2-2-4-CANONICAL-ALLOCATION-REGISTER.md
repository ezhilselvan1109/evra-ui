# Phase 03 M2.2.4 — Canonical Component ID Allocation Register (`EVRA-COMP-001`–`155`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-355` |
| **Title** | Phase 03 M2.2.4 — Canonical Component ID Allocation Register (`EVRA-COMP-001`–`155`) |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M2-016` `AUTHORIZE_M2_2_4`)* |
| **Owner** | Principal Software Architect & Inventory Lead |
| **Reviewer** | `Ezhil` *(Maintainer)* |
| **Approval Status** | `APPROVED` |
| **Source References** | `EVRA-DOC-348`, `EVRA-DOC-353`, `EVRA-DOC-354` |
| **Related Documents** | [04-M2-2-4-CANONICAL-COMPONENT-REGISTRY.md](./04-M2-2-4-CANONICAL-COMPONENT-REGISTRY.md) |
| **Scope** | Complete 1:1 sequential ledger assigning `EVRA-COMP-001`–`EVRA-COMP-155` to all `155` approved `IN_SCOPE` components. |
| **Purpose** | Establish immutable canonical ID-to-candidate mapping. |

## Change History

| Version | Date | Author | Summary of Change | Approval Status |
|---|---|---|---|---|
| `1.0.0` | `2026-12-17` | Principal Software Architect & Inventory Lead | Executed M2.2.4 canonical component ID allocation (`EVRA-COMP-001`–`EVRA-COMP-155`) atop approved baseline `d0d0914ec7943daf1a26cc1faffd7a33599d4230`. | `APPROVED` |

---

## 1. Sequential Allocation Ledger (`EVRA-COMP-001`–`EVRA-COMP-155`)

| Canonical ID | Source `CAND-ID` | Canonical Name | Slug | Category | `ADR-003` Tier | `DOC-151` Platform | Governing Decision | Target Wave *(Non-Binding)* |
|---|---|---|---|---|---|---|---|---|
| `EVRA-COMP-001` | `CAND-001` | `Box` | `box` | `CAT-001` `Layout Primitives` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1 Baseline)` |
| `EVRA-COMP-002` | `CAND-002` | `Stack` | `stack` | `CAT-001` `Layout Primitives` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-003` | `CAND-005` | `Flex` | `flex` | `CAT-001` `Layout Primitives` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-004` | `CAND-007` | `Spacer` | `spacer` | `CAT-001` `Layout Primitives` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `NOT_ASSIGNED` |
| `EVRA-COMP-005` | `CAND-008` | `AspectRatio` | `aspect-ratio` | `CAT-001` `Layout Primitives` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 2)` |
| `EVRA-COMP-006` | `CAND-009` | `Typography` | `typography` | `CAT-002` `Typography` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-007` | `CAND-011` | `Heading` | `heading` | `CAT-002` `Typography` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-008` | `CAND-014` | `InlineCode` | `inline-code` | `CAT-002` `Typography` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `NOT_ASSIGNED` |
| `EVRA-COMP-009` | `CAND-015` | `Blockquote` | `blockquote` | `CAT-002` `Typography` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `NOT_ASSIGNED` |
| `EVRA-COMP-010` | `CAND-016` | `HighlightText` | `highlight-text` | `CAT-002` `Typography` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `NOT_ASSIGNED` |
| `EVRA-COMP-011` | `CAND-017` | `Button` | `button` | `CAT-003` `Buttons` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-012` | `CAND-018` | `IconButton` | `icon-button` | `CAT-003` `Buttons` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-013` | `CAND-019` | `ToggleButton` | `toggle-button` | `CAT-003` `Buttons` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-014` | `CAND-020` | `ButtonGroup` | `button-group` | `CAT-003` `Buttons` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-015` | `CAND-021` | `SplitButton` | `split-button` | `CAT-003` `Buttons` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `DEC-M223-Q43` | `PROPOSED (Wave 2)` |
| `EVRA-COMP-016` | `CAND-022` | `Icon` | `icon` | `CAT-004` `Icons` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-017` | `CAND-024` | `Divider` | `divider` | `CAT-005` `Dividers & Separators` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-018` | `CAND-027` | `Surface` | `surface` | `CAT-006` `Surfaces & Elevation` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-019` | `CAND-030` | `Form` | `form` | `CAT-007` `Form Structure & Validation` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-020` | `CAND-031` | `FormField` | `form-field` | `CAT-007` `Form Structure & Validation` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-021` | `CAND-033` | `FormLabel` | `form-label` | `CAT-007` `Form Structure & Validation` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-022` | `CAND-034` | `FormHelperText` | `form-helper-text` | `CAT-007` `Form Structure & Validation` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-023` | `CAND-035` | `FormErrorMessage` | `form-error-message` | `CAT-007` `Form Structure & Validation` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-024` | `CAND-036` | `Fieldset` | `fieldset` | `CAT-007` `Form Structure & Validation` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `NOT_ASSIGNED` |
| `EVRA-COMP-025` | `CAND-037` | `Input` | `input` | `CAT-008` `Text Inputs` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-026` | `CAND-038` | `TextField` | `text-field` | `CAT-008` `Text Inputs` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-027` | `CAND-039` | `Textarea` | `textarea` | `CAT-008` `Text Inputs` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-028` | `CAND-040` | `PasswordInput` | `password-input` | `CAT-008` `Text Inputs` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 2)` |
| `EVRA-COMP-029` | `CAND-041` | `SearchInput` | `search-input` | `CAT-008` `Text Inputs` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 2)` |
| `EVRA-COMP-030` | `CAND-042` | `MaskedInput` | `masked-input` | `CAT-008` `Text Inputs` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `NOT_ASSIGNED` |
| `EVRA-COMP-031` | `CAND-043` | `NumberInput` | `number-input` | `CAT-009` `Numeric & Range Controls` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 2)` |
| `EVRA-COMP-032` | `CAND-044` | `Slider` | `slider` | `CAT-009` `Numeric & Range Controls` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 2)` |
| `EVRA-COMP-033` | `CAND-046` | `Rating` | `rating` | `CAT-009` `Numeric & Range Controls` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `NOT_ASSIGNED` |
| `EVRA-COMP-034` | `CAND-047` | `Checkbox` | `checkbox` | `CAT-010` `Selection Controls` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-035` | `CAND-048` | `CheckboxGroup` | `checkbox-group` | `CAT-010` `Selection Controls` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-036` | `CAND-049` | `Radio` | `radio` | `CAT-010` `Selection Controls` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-037` | `CAND-050` | `RadioGroup` | `radio-group` | `CAT-010` `Selection Controls` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-038` | `CAND-051` | `Switch` | `switch` | `CAT-010` `Selection Controls` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-039` | `CAND-052` | `Select` | `select` | `CAT-011` `Select & Combobox` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-040` | `CAND-053` | `Option` | `option` | `CAT-011` `Select & Combobox` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `DEC-M223-Q09` | `NOT_ASSIGNED` |
| `EVRA-COMP-041` | `CAND-054` | `Autocomplete` | `autocomplete` | `CAT-011` `Select & Combobox` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 2)` |
| `EVRA-COMP-042` | `CAND-055` | `Combobox` | `combobox` | `CAT-011` `Select & Combobox` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 2)` |
| `EVRA-COMP-043` | `CAND-057` | `DatePicker` | `date-picker` | `CAT-012` `Date & Time Pickers` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 2)` |
| `EVRA-COMP-044` | `CAND-058` | `DateRangePicker` | `date-range-picker` | `CAT-012` `Date & Time Pickers` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3)` |
| `EVRA-COMP-045` | `CAND-059` | `TimePicker` | `time-picker` | `CAT-012` `Date & Time Pickers` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3)` |
| `EVRA-COMP-046` | `CAND-060` | `DateTimePicker` | `date-time-picker` | `CAT-012` `Date & Time Pickers` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3)` |
| `EVRA-COMP-047` | `CAND-061` | `DateField` | `date-field` | `CAT-012` `Date & Time Pickers` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `NOT_ASSIGNED` |
| `EVRA-COMP-048` | `CAND-062` | `FileUpload` | `file-upload` | `CAT-013` `File Upload & Dropzones` | `HEADLESS_AND_STYLED` | `WEB_PRIMARY_NATIVE_ADAPTED` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3 - Q-021)` |
| `EVRA-COMP-049` | `CAND-063` | `Dropzone` | `dropzone` | `CAT-013` `File Upload & Dropzones` | `HEADLESS_AND_STYLED` | `WEB_PRIMARY_NATIVE_ADAPTED` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3 - Q-021)` |
| `EVRA-COMP-050` | `CAND-066` | `PinInput` | `pin-input` | `CAT-014` `Token & Verification Inputs` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 2)` |
| `EVRA-COMP-051` | `CAND-068` | `TagInput` | `tag-input` | `CAT-014` `Token & Verification Inputs` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 2)` |
| `EVRA-COMP-052` | `CAND-069` | `ColorInput` | `color-input` | `CAT-014` `Token & Verification Inputs` | `HEADLESS_AND_STYLED` | `WEB_PRIMARY_NATIVE_ADAPTED` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3)` |
| `EVRA-COMP-053` | `CAND-070` | `Link` | `link` | `CAT-015` `Navigation Bars & Links` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-054` | `CAND-071` | `NavBar` | `nav-bar` | `CAT-015` `Navigation Bars & Links` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 2)` |
| `EVRA-COMP-055` | `CAND-072` | `NavRail` | `nav-rail` | `CAT-015` `Navigation Bars & Links` | `HEADLESS_AND_STYLED` | `WEB_PRIMARY_NATIVE_ADAPTED` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3)` |
| `EVRA-COMP-056` | `CAND-073` | `BottomNavBar` | `bottom-nav-bar` | `CAT-015` `Navigation Bars & Links` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 2)` |
| `EVRA-COMP-057` | `CAND-074` | `Tabs` | `tabs` | `CAT-016` `Tabs, Breadcrumbs & Steppers` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-058` | `CAND-075` | `SegmentedControl` | `segmented-control` | `CAT-016` `Tabs, Breadcrumbs & Steppers` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 2)` |
| `EVRA-COMP-059` | `CAND-076` | `Breadcrumbs` | `breadcrumbs` | `CAT-016` `Tabs, Breadcrumbs & Steppers` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-060` | `CAND-077` | `Stepper` | `stepper` | `CAT-016` `Tabs, Breadcrumbs & Steppers` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 2)` |
| `EVRA-COMP-061` | `CAND-078` | `Menu` | `menu` | `CAT-017` `Menus & Pagination` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-062` | `CAND-079` | `ContextMenu` | `context-menu` | `CAT-017` `Menus & Pagination` | `HEADLESS_AND_STYLED` | `WEB_PRIMARY_NATIVE_ADAPTED` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3)` |
| `EVRA-COMP-063` | `CAND-081` | `Pagination` | `pagination` | `CAT-017` `Menus & Pagination` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-064` | `CAND-082` | `Avatar` | `avatar` | `CAT-018` `Avatars, Badges & Chips` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-065` | `CAND-083` | `AvatarGroup` | `avatar-group` | `CAT-018` `Avatars, Badges & Chips` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 2)` |
| `EVRA-COMP-066` | `CAND-084` | `Badge` | `badge` | `CAT-018` `Avatars, Badges & Chips` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-067` | `CAND-086` | `Tag` | `tag` | `CAT-018` `Avatars, Badges & Chips` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `DEC-M223-Q16` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-068` | `CAND-087` | `Chip` | `chip` | `CAT-018` `Avatars, Badges & Chips` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `DEC-M223-Q16` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-069` | `CAND-088` | `Card` | `card` | `CAT-019` `Cards & Disclosure Content` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-070` | `CAND-089` | `StatCard` | `stat-card` | `CAT-019` `Cards & Disclosure Content` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3)` |
| `EVRA-COMP-071` | `CAND-090` | `Accordion` | `accordion` | `CAT-019` `Cards & Disclosure Content` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-072` | `CAND-091` | `Collapsible` | `collapsible` | `CAT-019` `Cards & Disclosure Content` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-073` | `CAND-093` | `List` | `list` | `CAT-020` `Lists & Trees` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-074` | `CAND-094` | `DescriptionList` | `description-list` | `CAT-020` `Lists & Trees` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 2)` |
| `EVRA-COMP-075` | `CAND-095` | `TreeView` | `tree-view` | `CAT-020` `Lists & Trees` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3 - Q-021)` |
| `EVRA-COMP-076` | `CAND-096` | `Timeline` | `timeline` | `CAT-020` `Lists & Trees` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3)` |
| `EVRA-COMP-077` | `CAND-097` | `Table` | `table` | `CAT-021` `Data Tables` | `STYLED_ONLY` | `WEB_PRIMARY_NATIVE_ADAPTED` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-078` | `CAND-098` | `DataTable` | `data-table` | `CAT-021` `Data Tables` | `HEADLESS_AND_STYLED` | `WEB_PRIMARY_NATIVE_ADAPTED` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3 - Q-021)` |
| `EVRA-COMP-079` | `CAND-099` | `Image` | `image` | `CAT-022` `Media & Galleries` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-080` | `CAND-100` | `Carousel` | `carousel` | `CAT-022` `Media & Galleries` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3)` |
| `EVRA-COMP-081` | `CAND-101` | `ImageGallery` | `image-gallery` | `CAT-022` `Media & Galleries` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3)` |
| `EVRA-COMP-082` | `CAND-103` | `ChartContainer` | `chart-container` | `CAT-023` `Data Visualization` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3 - Q-021)` |
| `EVRA-COMP-083` | `CAND-104` | `BarChart` | `bar-chart` | `CAT-023` `Data Visualization` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3 - Q-021)` |
| `EVRA-COMP-084` | `CAND-105` | `LineChart` | `line-chart` | `CAT-023` `Data Visualization` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3 - Q-021)` |
| `EVRA-COMP-085` | `CAND-106` | `AreaChart` | `area-chart` | `CAT-023` `Data Visualization` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3 - Q-021)` |
| `EVRA-COMP-086` | `CAND-107` | `PieChart` | `pie-chart` | `CAT-023` `Data Visualization` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3 - Q-021)` |
| `EVRA-COMP-087` | `CAND-108` | `Sparkline` | `sparkline` | `CAT-023` `Data Visualization` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 2)` |
| `EVRA-COMP-088` | `CAND-110` | `Alert` | `alert` | `CAT-024` `Alerts & Banners` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-089` | `CAND-111` | `Banner` | `banner` | `CAT-024` `Alerts & Banners` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 2)` |
| `EVRA-COMP-090` | `CAND-113` | `Toast` | `toast` | `CAT-025` `Toasts & Notifications` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-091` | `CAND-115` | `ToastProvider` | `toast-provider` | `CAT-025` `Toasts & Notifications` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-092` | `CAND-117` | `Spinner` | `spinner` | `CAT-026` `Progress & Loading` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-093` | `CAND-118` | `Progress` | `progress` | `CAT-026` `Progress & Loading` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-094` | `CAND-121` | `Skeleton` | `skeleton` | `CAT-026` `Progress & Loading` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-095` | `CAND-122` | `LoadingOverlay` | `loading-overlay` | `CAT-026` `Progress & Loading` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 2)` |
| `EVRA-COMP-096` | `CAND-123` | `Dialog` | `dialog` | `CAT-027` `Dialogs & Modals` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-097` | `CAND-124` | `AlertDialog` | `alert-dialog` | `CAT-027` `Dialogs & Modals` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-098` | `CAND-125` | `Tooltip` | `tooltip` | `CAT-028` `Tooltips & Popovers` | `HEADLESS_AND_STYLED` | `WEB_PRIMARY_NATIVE_ADAPTED` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-099` | `CAND-126` | `Popover` | `popover` | `CAT-028` `Tooltips & Popovers` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-100` | `CAND-128` | `EmptyState` | `empty-state` | `CAT-029` `Empty States & Error Fallbacks` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-101` | `CAND-129` | `ErrorFallback` | `error-fallback` | `CAT-029` `Empty States & Error Fallbacks` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-102` | `CAND-131` | `AppShell` | `app-shell` | `CAT-030` `Application Shells` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 2)` |
| `EVRA-COMP-103` | `CAND-132` | `Grid` | `grid` | `CAT-031` `Grid Systems` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-104` | `CAND-134` | `MasonryGrid` | `masonry-grid` | `CAT-031` `Grid Systems` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3)` |
| `EVRA-COMP-105` | `CAND-136` | `SplitPane` | `split-pane` | `CAT-032` `Split & Resizable Panes` | `HEADLESS_AND_STYLED` | `WEB_PRIMARY_NATIVE_ADAPTED` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3 - Q-021)` |
| `EVRA-COMP-106` | `CAND-138` | `Drawer` | `drawer` | `CAT-033` `Drawers & Bottom Sheets` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-107` | `CAND-140` | `BottomSheet` | `bottom-sheet` | `CAT-033` `Drawers & Bottom Sheets` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 2)` |
| `EVRA-COMP-108` | `CAND-141` | `ActionSheet` | `action-sheet` | `CAT-033` `Drawers & Bottom Sheets` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 2)` |
| `EVRA-COMP-109` | `CAND-142` | `ScrollArea` | `scroll-area` | `CAT-034` `Scroll Areas & Virtualization` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 2)` |
| `EVRA-COMP-110` | `CAND-143` | `VirtualList` | `virtual-list` | `CAT-034` `Scroll Areas & Virtualization` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3 - Q-021)` |
| `EVRA-COMP-111` | `CAND-145` | `StickyHeaderSection` | `sticky-header-section` | `CAT-034` `Scroll Areas & Virtualization` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3)` |
| `EVRA-COMP-112` | `CAND-146` | `Container` | `container` | `CAT-035` `Responsive & Adaptive Containers` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-113` | `CAND-147` | `SafeAreaContainer` | `safe-area-container` | `CAT-035` `Responsive & Adaptive Containers` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 2)` |
| `EVRA-COMP-114` | `CAND-148` | `MasterDetailLayout` | `master-detail-layout` | `CAT-035` `Responsive & Adaptive Containers` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3)` |
| `EVRA-COMP-115` | `CAND-150` | `Calendar` | `calendar` | `CAT-036` `Date and Time` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 2)` |
| `EVRA-COMP-116` | `CAND-153` | `TimeClock` | `time-clock` | `CAT-036` `Date and Time` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3)` |
| `EVRA-COMP-117` | `CAND-155` | `EventCalendar` | `event-calendar` | `CAT-037` `Scheduling` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3 - Q-021)` |
| `EVRA-COMP-118` | `CAND-159` | `TimeSlotPicker` | `time-slot-picker` | `CAT-037` `Scheduling` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3 - Q-021)` |
| `EVRA-COMP-119` | `CAND-160` | `CommandPalette` | `command-palette` | `CAT-038` `Command & Shortcut Palettes` | `HEADLESS_AND_STYLED` | `WEB_PRIMARY_NATIVE_ADAPTED` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3 - Q-021)` |
| `EVRA-COMP-120` | `CAND-161` | `Kbd` | `kbd` | `CAT-038` `Command & Shortcut Palettes` | `STYLED_ONLY` | `WEB_ONLY` | `DEC-M223-Q42` | `PROPOSED (Wave 2)` |
| `EVRA-COMP-121` | `CAND-163` | `MarkdownEditor` | `markdown-editor` | `CAT-039` `Rich Text & Markdown` | `HEADLESS_AND_STYLED` | `WEB_PRIMARY_NATIVE_ADAPTED` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3 - Q-021)` |
| `EVRA-COMP-122` | `CAND-164` | `MarkdownRenderer` | `markdown-renderer` | `CAT-039` `Rich Text & Markdown` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3 - Q-021)` |
| `EVRA-COMP-123` | `CAND-165` | `CodeBlock` | `code-block` | `CAT-040` `Code & Technical Content` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 2)` |
| `EVRA-COMP-124` | `CAND-166` | `DiffViewer` | `diff-viewer` | `CAT-040` `Code & Technical Content` | `HEADLESS_AND_STYLED` | `WEB_PRIMARY_NATIVE_ADAPTED` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3 - Q-021)` |
| `EVRA-COMP-125` | `CAND-167` | `JsonInspector` | `json-inspector` | `CAT-040` `Code & Technical Content` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3)` |
| `EVRA-COMP-126` | `CAND-169` | `SortableList` | `sortable-list` | `CAT-041` `Sortable & Drag-Reorder` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3 - Q-021)` |
| `EVRA-COMP-127` | `CAND-171` | `FilterBar` | `filter-bar` | `CAT-042` `Search, Filter & Query Builders` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3 - Q-021)` |
| `EVRA-COMP-128` | `CAND-172` | `FacetedFilterGroup` | `faceted-filter-group` | `CAT-042` `Search, Filter & Query Builders` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3 - Q-021)` |
| `EVRA-COMP-129` | `CAND-174` | `SortSelector` | `sort-selector` | `CAT-042` `Search, Filter & Query Builders` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 2)` |
| `EVRA-COMP-130` | `CAND-175` | `Tour` | `tour` | `CAT-043` `Guided Tours & Onboarding` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3 - Q-021)` |
| `EVRA-COMP-131` | `CAND-177` | `OnboardingChecklist` | `onboarding-checklist` | `CAT-043` `Guided Tours & Onboarding` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3 - Q-021)` |
| `EVRA-COMP-132` | `CAND-178` | `FeatureBeacon` | `feature-beacon` | `CAT-043` `Guided Tours & Onboarding` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3 - Q-021)` |
| `EVRA-COMP-133` | `CAND-179` | `ThemeProvider` | `theme-provider` | `CAT-044` `Providers` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1 Baseline)` |
| `EVRA-COMP-134` | `CAND-180` | `EvraProvider` | `evra-provider` | `CAT-044` `Providers` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-135` | `CAND-181` | `DirectionProvider` | `direction-provider` | `CAT-044` `Providers` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-136` | `CAND-182` | `ReducedMotionProvider` | `reduced-motion-provider` | `CAT-044` `Providers` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-137` | `CAND-183` | `Portal` | `portal` | `CAT-045` `Portals & Overlay Layers` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-138` | `CAND-184` | `PortalHost` | `portal-host` | `CAT-045` `Portals & Overlay Layers` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-139` | `CAND-185` | `Overlay` | `overlay` | `CAT-045` `Portals & Overlay Layers` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-140` | `CAND-188` | `FocusScope` | `focus-scope` | `CAT-046` `Focus & Interaction Guards` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-141` | `CAND-189` | `RovingFocusGroup` | `roving-focus-group` | `CAT-046` `Focus & Interaction Guards` | `HEADLESS_AND_STYLED` | `WEB_PRIMARY_NATIVE_ADAPTED` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-142` | `CAND-190` | `DismissableLayer` | `dismissable-layer` | `CAT-046` `Focus & Interaction Guards` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-143` | `CAND-191` | `ScrollLock` | `scroll-lock` | `CAT-046` `Focus & Interaction Guards` | `HEADLESS_AND_STYLED` | `WEB_PRIMARY_NATIVE_ADAPTED` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-144` | `CAND-192` | `VisuallyHidden` | `visually-hidden` | `CAT-047` `Accessibility Helpers` | `STYLED_ONLY` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-145` | `CAND-193` | `LiveRegion` | `live-region` | `CAT-047` `Accessibility Helpers` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-146` | `CAND-195` | `SkipLink` | `skip-link` | `CAT-047` `Accessibility Helpers` | `STYLED_WITH_BASIC_BEHAVIOR` | `WEB_ONLY` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-147` | `CAND-196` | `FloatingAnchor` | `floating-anchor` | `CAT-048` `Positioning & Floating Anchors` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-148` | `CAND-197` | `Positioner` | `positioner` | `CAT-048` `Positioning & Floating Anchors` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-149` | `CAND-199` | `ClientOnly` | `client-only` | `CAT-049` `SSR, Hydration & Error Boundaries` | `STYLED_WITH_BASIC_BEHAVIOR` | `WEB_ONLY` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-150` | `CAND-201` | `ErrorBoundary` | `error-boundary` | `CAT-049` `SSR, Hydration & Error Boundaries` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-151` | `CAND-202` | `ThemeInitScript` | `theme-init-script` | `CAT-049` `SSR, Hydration & Error Boundaries` | `STYLED_WITH_BASIC_BEHAVIOR` | `WEB_ONLY` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 1)` |
| `EVRA-COMP-152` | `CAND-203` | `BreakpointShow` | `breakpoint-show` | `CAT-050` `Responsive & Capability Primitives` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 2)` |
| `EVRA-COMP-153` | `CAND-205` | `ResizeObserverBox` | `resize-observer-box` | `CAT-050` `Responsive & Capability Primitives` | `HEADLESS_AND_STYLED` | `SHARED_CONTRACT_WEB_NATIVE` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 2)` |
| `EVRA-COMP-154` | `CAND-206` | `ViewportSentinel` | `viewport-sentinel` | `CAT-050` `Responsive & Capability Primitives` | `HEADLESS_AND_STYLED` | `WEB_PRIMARY_NATIVE_ADAPTED` | `M223-SCOPE-GATE / BASELINE` | `PROPOSED (Wave 3)` |
| `EVRA-COMP-155` | `CAND-207` | `OutsidePressDetector` | `outside-press-detector` | `CAT-050` `Responsive & Capability Primitives` | `STYLED_WITH_BASIC_BEHAVIOR` | `SHARED_CONTRACT_WEB_NATIVE` | `DEC-M223-Q35` | `NOT_ASSIGNED` |
