# Form Categories (`CAT-007` – `CAT-014`)

| Field | Value |
|---|---|
| **Document ID** | `EVRA-DOC-123` |
| **Title** | Form Categories (`CAT-007` – `CAT-014`) |
| **Version** | `1.0.0` |
| **Status** | `APPROVED` |
| **Approved Date** | `2026-12-17` |
| **Approved By** | `Ezhil` *(Maintainer — `DEC-P3-M1-001`, `DEC-P3-M1-002`, `DEC-P3-M1-003`; M1.1 evidence `EVRA-DOC-133`–`139`)* |
| **Created Date** | `2026-12-17` |
| **Updated Date** | `2026-12-17` |
| **Owner** | Principal Software Architect & Form Systems Lead |
| **Reviewer** | Maintainer (`Ezhil` — Approved `2026-12-17`) |
| **Purpose** | Define, bound, and classify all eight component categories in the `Forms` domain (`07–14`) with complete 15-field taxonomy specifications. |
| **Scope** | `CAT-007` through `CAT-014` (`Forms`, `07–14`): form wrappers, text inputs, numeric/range controls, selection controls, selectors/comboboxes, form pickers, uploads, and structured token/OTP inputs. |
| **Related Documents** | [01-M1-COMPONENT-TAXONOMY-OVERVIEW.md](./01-M1-COMPONENT-TAXONOMY-OVERVIEW.md), [02-50-CATEGORY-MASTER-CATALOGUE.md](./02-50-CATEGORY-MASTER-CATALOGUE.md), [03-FOUNDATION-CATEGORIES.md](./03-FOUNDATION-CATEGORIES.md), [09-SPECIALIZED-CATEGORIES.md](./09-SPECIALIZED-CATEGORIES.md), [11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md](./11-COMPONENT-CATEGORY-OWNERSHIP-MATRIX.md) |
| **Source References** | `SRC-003` Section 2 (`L94`, `07–14`: *"User input and validation"*), Section 4B (`L342` `selection` -> `Checkbox`), Section 6 (`TextField`, `Input`, `FormLabel`, `FormHelperText`, `Select`, `Option`, `Autocomplete`, `DatePicker`, `FileUpload`, `Dropzone`), Section 8 (`Combobox`, `Checkbox`). |

---

## 1. Domain Purpose & Structural Rules

The **Forms** domain (`CAT-007`–`CAT-014`) encompasses all interactive user-input controls, structured field composition wrappers, and form-bound selection/upload primitives. State ownership across all stateful controls uses `@evra-ui/core`'s `useControllableState` (`FR-007`–`008`, `CBR-003`, `CBR-006`) without embedding domain business validation schemas (`EVRA-DOC-009` Sec. 3).

---

## 2. Category Specifications (`CAT-007` – `CAT-014`)

### `CAT-007` — Form Structure & Validation `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-007` |
| **2. Category Number** | `07` |
| **3. Canonical Category Name** | `Form Structure & Validation` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `form-structure-and-validation` |
| **5. Domain** | `Forms` |
| **6. Concise Definition** | Structural form containers and accessible field metadata primitives wiring labels, required indicators, descriptions, and validation messages. |
| **7. Primary Responsibility** | Associate accessible field labels, helper hints, and invalid error feedback deterministically (`useId()` SSR-safe on Web) across arbitrary input controls. |
| **8. Scope and Boundaries** | Includes `<Form>` wrapper, `<FormField>`/`<FormControl>` context, labels, helper/error slots, and `<Fieldset>`; excludes actual value-capturing inputs and application form-state libraries (`react-hook-form` adapters stay consumer-owned). |
| **9. Representative Components** | `Form`, `FormField`, `FormControl`, `FormLabel`, `FormHelperText`, `FormErrorMessage`, `Fieldset`, `Legend` |
| **10. Explicit Exclusions** | `TextField`, `Input` -> `CAT-008` (`Text Inputs`); `Alert` -> `CAT-024` (`Alerts & Banners`); `Typography` -> `CAT-002` (`Typography`). |
| **11. Related Categories** | `CAT-008` (`Text Inputs`), `CAT-010` (`Selection Controls`), `CAT-011` (`Select & Combobox`), `CAT-024` (`Alerts & Banners`). |
| **12. Web Applicability** | `YES` (`<form>`, `<label htmlFor>`, `<fieldset>`, `aria-describedby`, `aria-errormessage`, `aria-invalid`, deterministic React `useId()`). |
| **13. Native Applicability** | `YES` (`<View>` field context coordinating label `nativeID`, `accessibilityLabelledBy` Android / context propagation, and `AccessibilityInfo` error announcements). |
| **14. Classification** | `Shared State Context + Separate Web/Native Bindings` (`STYLED_WITH_BASIC_BEHAVIOR` / `HEADLESS_AND_STYLED`). |
| **15. Ownership Rationale** | `FormLabel` and `FormHelperText` (`SRC-003` L568) serve every form control category uniformly and must not be duplicated per input type. |

### `CAT-008` — Text Inputs `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-008` |
| **2. Category Number** | `08` |
| **3. Canonical Category Name** | `Text Inputs` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `text-inputs` |
| **5. Domain** | `Forms` |
| **6. Concise Definition** | Character-based text entry fields including single-line inputs, composed text fields, multi-line textareas, password visibility inputs, and search inputs. |
| **7. Primary Responsibility** | Provide consistent controlled/uncontrolled text editing with prefix/suffix adornments, clear/reveal triggers, disabled/read-only/invalid states, and host `ref.focus()` forwarding. |
| **8. Scope and Boundaries** | Includes plain, masked, password, search, and multiline text inputs; excludes rich-text WYSIWYG/Markdown editors, dropdown filterable comboboxes, and numeric sliders/steppers. |
| **9. Representative Components** | `Input`, `TextField`, `Textarea`, `PasswordInput`, `SearchInput`, `MaskedInput` |
| **10. Explicit Exclusions** | `NumberInput`, `Slider` -> `CAT-009` (`Numeric & Range Controls`); `Autocomplete`, `Combobox` -> `CAT-011` (`Select & Combobox`); `PinInput`, `OtpInput` -> `CAT-014` (`Token & Verification Inputs`); `RichTextEditor` -> `CAT-039` (`Rich Text & Markdown`). |
| **11. Related Categories** | `CAT-007` (`Form Structure & Validation`), `CAT-011` (`Select & Combobox`), `CAT-014` (`Token & Verification Inputs`). |
| **12. Web Applicability** | `YES` (`<input>`, `<textarea>`, `inputMode`, `autoComplete`, HTML constraint attributes, `:focus-visible`, `onChange`). |
| **13. Native Applicability** | `YES` (`<TextInput>`, `secureTextEntry`, `keyboardType`, `returnKeyType`, `placeholderTextColor`, `allowFontScaling`, `TextInput` ref). |
| **14. Classification** | `Shared Contract (`value`/`defaultValue`) + Separate Web/Native Hosts` (`STYLED_WITH_BASIC_BEHAVIOR`). |
| **15. Ownership Rationale** | `Input` and `TextField` (`SRC-003` L568, L764) form the foundational text entry family composing `CAT-007` label/helper slots. |

### `CAT-009` — Numeric & Range Controls `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-009` |
| **2. Category Number** | `09` |
| **3. Canonical Category Name** | `Numeric & Range Controls` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `numeric-and-range-controls` |
| **5. Domain** | `Forms` |
| **6. Concise Definition** | Bounded numeric input steppers, single- and dual-thumb range sliders, and discrete star/level rating controls. |
| **7. Primary Responsibility** | Enforce `min`/`max`/`step` clamping via `@evra-ui/core` pure math algorithms while providing keyboard, click-step (`SC 2.5.7`), and touch increment/decrement paths. |
| **8. Scope and Boundaries** | Includes steppers, sliders, and rating pickers; excludes passive determinate progress meters (`Progress`) and freeform text inputs (`Input`). |
| **9. Representative Components** | `NumberInput`, `Slider`, `RangeSlider`, `Rating` |
| **10. Explicit Exclusions** | `Progress` -> `CAT-026` (`Progress & Loading`); `Input` -> `CAT-008` (`Text Inputs`). |
| **11. Related Categories** | `CAT-007` (`Form Structure & Validation`), `CAT-008` (`Text Inputs`), `CAT-026` (`Progress & Loading`). |
| **12. Web Applicability** | `YES` (`role="slider"`, `aria-valuenow`/`min`/`max`, Home/End/PageUp/Arrow stepping, plus pointer/click track & step alternatives per `WCAG 2.2 SC 2.5.7`). |
| **13. Native Applicability** | `YES` (`accessibilityRole="adjustable"`, `onAccessibilityAction` increment/decrement + touch/tap step alternatives). |
| **14. Classification** | `Shared Clamping/Step Math (`@evra-ui/core`) + Separate Web/Native Gesture Adapters` (`HEADLESS_AND_STYLED` / `STYLED_WITH_BASIC_BEHAVIOR`). |
| **15. Ownership Rationale** | Groups continuous/discrete numeric inputs under shared `@evra-ui/core` `clamp()`/`stepValue()` algorithms and `SC 2.5.7` accessibility requirements. |

### `CAT-010` — Selection Controls `[PROPOSED (Source-Adapted)]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-010` |
| **2. Category Number** | `10` |
| **3. Canonical Category Name** | `Selection Controls` `[PROPOSED (Source-Adapted)]` *(Refines `SRC-003` L342 `"selection"` slug)* |
| **4. Stable Kebab-Case Slug** | `selection-controls` *(Alias note: supersedes draft `"selection"` slug in `SRC-003` L342)* |
| **5. Domain** | `Forms` |
| **6. Concise Definition** | Direct boolean, tri-state, and single-choice selection toggles for forms (`Checkbox`, `Radio`, `Switch`). |
| **7. Primary Responsibility** | Manage checked, unchecked, and indeterminate states (including radio-group keyboard arrow traversal and native switch semantics) cleanly for form inputs. |
| **8. Scope and Boundaries** | Includes binary/indeterminate/radio form selection inputs and their group wrappers; excludes instant action `ToggleButton`, dropdown `Select`, and view-switching `SegmentedControl`. |
| **9. Representative Components** | `Checkbox`, `CheckboxGroup`, `Radio`, `RadioGroup`, `Switch` |
| **10. Explicit Exclusions** | `ToggleButton` -> `CAT-003` (`Buttons`); `Select`, `Option` -> `CAT-011` (`Select & Combobox`); `SegmentedControl` -> `CAT-016` (`Tabs, Breadcrumbs & Steppers`). |
| **11. Related Categories** | `CAT-003` (`Buttons`), `CAT-007` (`Form Structure & Validation`), `CAT-011` (`Select & Combobox`), `CAT-021` (`Data Tables` uses `Checkbox`). |
| **12. Web Applicability** | `YES` (`<input type="checkbox">` / `<input type="radio">`, `role="switch"` + `aria-checked="mixed"`, `Space` toggle, `Arrow` roving in `RadioGroup`, `>= 24x24 CSS px` target/spacing per `SC 2.5.8`). |
| **13. Native Applicability** | `YES` (`<Pressable>` / native switch adapter, `accessibilityRole` `"checkbox"` / `"radio"` / `"switch"`, `accessibilityState={{ checked }}`, `hitSlop` >= `44x44 pt` / `48x48 dp`). |
| **14. Classification** | `Shared Selection State (`@evra-ui/core`) + Separate Web/Native Headless & Styled` (`HEADLESS_AND_STYLED` / `STYLED_WITH_BASIC_BEHAVIOR`). |
| **15. Ownership Rationale** | Preserves `SRC-003` L342–351 assignment of `Checkbox` (`both`, `HEADLESS_AND_STYLED`) to Forms selection while disambiguating the category name from generic collection selection. |

### `CAT-011` — Select & Combobox `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-011` |
| **2. Category Number** | `11` |
| **3. Canonical Category Name** | `Select & Combobox` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `select-and-combobox` |
| **5. Domain** | `Forms` |
| **6. Concise Definition** | Popup option selectors, multi-select dropdowns, searchable comboboxes, and typeahead autocomplete inputs. |
| **7. Primary Responsibility** | Coordinate text/trigger input, popup listbox placement (`CAT-048`), typeahead/filtering state (`@evra-ui/core` collection model), and keyboard/screen-reader active option selection. |
| **8. Scope and Boundaries** | Includes `Select`, `Option`, `OptGroup`, `Combobox`, `Autocomplete`, and `MultiSelect`; excludes command invocation `Menu`, `Popover` generic shells, and bare `List` display items. |
| **9. Representative Components** | `Select`, `Option`, `OptGroup`, `Autocomplete`, `Combobox`, `MultiSelect` |
| **10. Explicit Exclusions** | `Menu` -> `CAT-017` (`Menus & Pagination`); `Popover` -> `CAT-028` (`Tooltips & Popovers`); `List` -> `CAT-020` (`Lists & Trees`). |
| **11. Related Categories** | `CAT-008` (`Text Inputs`), `CAT-017` (`Menus & Pagination`), `CAT-020` (`Lists & Trees`), `CAT-028` (`Tooltips & Popovers`), `CAT-048` (`Positioning & Floating Anchors`). |
| **12. Web Applicability** | `YES` (`role="combobox"`/`"listbox"`/`"option"`, `aria-activedescendant`, Escape/Enter/Arrow traversal, `FocusScope`/dismissal via `@evra-ui/headless-web`). |
| **13. Native Applicability** | `YES` (triggers modal/sheet option list via `@evra-ui/native/headless`, Android `onRequestClose`, searchable filter header for `Combobox`/`Autocomplete`). |
| **14. Classification** | `Shared Collection State (`@evra-ui/core`) + Platform Headless & Styled Split` (`HEADLESS_AND_STYLED` per `ADR-003`). |
| **15. Ownership Rationale** | Groups `Select`, `Option`, `Autocomplete`, and `Combobox` (`SRC-003` L569–570, L651, L679) around one shared option-selection state model (`useSelectionState`). |

### `CAT-012` — Date & Time Pickers `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-012` |
| **2. Category Number** | `12` |
| **3. Canonical Category Name** | `Date & Time Pickers` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `date-and-time-pickers` |
| **5. Domain** | `Forms` |
| **6. Concise Definition** | Form-integrated date, time, and date-range input triggers combining formatted field entry with popup calendar or time selection. |
| **7. Primary Responsibility** | Compose text/trigger inputs, floating/modal shells (`Popover` / sheet), and calendar/clock widgets (`CAT-036`) to produce validated form date/time values. |
| **8. Scope and Boundaries** | Includes picker fields and segmented date-text inputs; excludes standalone embedded calendars (`Calendar`) and event schedulers (`EventCalendar`). |
| **9. Representative Components** | `DatePicker`, `DateRangePicker`, `TimePicker`, `DateTimePicker`, `DateField` |
| **10. Explicit Exclusions** | `Calendar`, `RangeCalendar`, `TimeClock` -> `CAT-036` (`Date and Time` in Specialized); `EventCalendar` -> `CAT-037` (`Scheduling`); `Popover` -> `CAT-028` (`Tooltips & Popovers`). |
| **11. Related Categories** | `CAT-007` (`Form Structure & Validation`), `CAT-008` (`Text Inputs`), `CAT-028` (`Tooltips & Popovers`), `CAT-036` (`Date and Time`). |
| **12. Web Applicability** | `YES` (input/trigger + `Popover` + `CAT-036 Calendar` composition, resolving `SRC-003` L571 `DatePicker -> Popover, Calendar, Navigation`). |
| **13. Native Applicability** | `YES` (pressable form field opening bottom-sheet/modal `Calendar` or wheel/time picker without native C++/Swift modules unless consumer-bridged). |
| **14. Classification** | `Shared Value/Constraint Formatting (`@evra-ui/core`) + Composite Web/Native` (`HEADLESS_AND_STYLED`). |
| **15. Ownership Rationale** | Preserves `SRC-003` L106 (`Calendar` -> `Date and Time`) while keeping form field `DatePicker` (`SRC-003` L571) properly housed inside `Forms`. |

### `CAT-013` — File Upload & Dropzones `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-013` |
| **2. Category Number** | `13` |
| **3. Canonical Category Name** | `File Upload & Dropzones` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `file-upload-and-dropzones` |
| **5. Domain** | `Forms` |
| **6. Concise Definition** | File selection triggers, drag-and-drop upload targets, and selected-file queue item wrappers. |
| **7. Primary Responsibility** | Present accessible file selection surfaces and compose `Button`, `Dropzone`, and `Progress` without bundling network upload transport logic (`EVRA-DOC-009`). |
| **8. Scope and Boundaries** | Includes UI trigger/drop regions and client-side file metadata cards; excludes HTTP/multipart upload networking (`consumer`) and generic sortable list dragging (`CAT-041`). |
| **9. Representative Components** | `FileUpload`, `Dropzone`, `FileInput`, `FileAttachmentItem` |
| **10. Explicit Exclusions** | `Progress` -> `CAT-026` (`Progress & Loading`); `SortableList` -> `CAT-041` (`Sortable & Drag-Reorder`); HTTP upload calls -> Consumer app (`EVRA-DOC-009`). |
| **11. Related Categories** | `CAT-003` (`Buttons`), `CAT-026` (`Progress & Loading`), `CAT-007` (`Form Structure & Validation`). |
| **12. Web Applicability** | `PRIMARY` (`<input type="file">`, HTML5 `dragenter`/`dragover`/`drop` events, keyboard-focusable trigger button). |
| **13. Native Applicability** | `ADAPTED` (no browser drag-and-drop `Dropzone`; renders pressable trigger card delegating file picking to consumer-supplied Expo `DocumentPicker`/`ImagePicker` callbacks per `CON-008` and `EVRA-DOC-013` L195). |
| **14. Classification** | `Web-Primary Drag/Drop + Native Callback-Adapted Form Control` (`STYLED_WITH_BASIC_BEHAVIOR` / `HEADLESS_AND_STYLED`). |
| **15. Ownership Rationale** | Resolves `EVRA-DOC-013` L195 & `Q-021` by giving `FileUpload` and `Dropzone` (`SRC-003` L575) explicit Form ownership and clean Expo-safe Native boundary rules. |

### `CAT-014` — Token & Verification Inputs `[PROPOSED]`

| Field | Specification |
|---|---|
| **1. Category ID** | `CAT-014` |
| **2. Category Number** | `14` |
| **3. Canonical Category Name** | `Token & Verification Inputs` `[PROPOSED]` |
| **4. Stable Kebab-Case Slug** | `token-and-verification-inputs` |
| **5. Domain** | `Forms` |
| **6. Concise Definition** | Segmented OTP/PIN digit entry controls, inline multi-tag text inputs, and structured color swatch/hex input controls. |
| **7. Primary Responsibility** | Coordinate multi-slot keyboard auto-advance/paste behavior (`PinInput`/`OtpInput`), inline removable chip creation (`TagInput`), and validated short structured form tokens. |
| **8. Scope and Boundaries** | Includes segmented character inputs, inline tag input fields, and hex/color inputs; excludes standard single-box inputs (`CAT-008`), standalone non-editable tags (`CAT-018`), and dropdown `MultiSelect` (`CAT-011`). |
| **9. Representative Components** | `PinInput`, `OtpInput`, `TagInput`, `ColorInput` |
| **10. Explicit Exclusions** | `Input` -> `CAT-008` (`Text Inputs`); `MultiSelect` -> `CAT-011` (`Select & Combobox`); `Chip`, `Badge` -> `CAT-018` (`Avatars, Badges & Chips`). |
| **11. Related Categories** | `CAT-008` (`Text Inputs`), `CAT-011` (`Select & Combobox`), `CAT-018` (`Avatars, Badges & Chips`). |
| **12. Web Applicability** | `YES` (`autocomplete="one-time-code"`, segmented focus movement, Backspace/Paste distribution across slots). |
| **13. Native Applicability** | `YES` (`textContentType="oneTimeCode"` iOS, `autoComplete="sms-otp"` Android, single hidden/grouped `TextInput` or managed refs). |
| **14. Classification** | `Shared Slot/Token State (`@evra-ui/core`) + Separate Web/Native Focus Input Mechanics` (`HEADLESS_AND_STYLED`). |
| **15. Ownership Rationale** | Distinct multi-slot/tokenized entry mechanics separate cleanly from plain `Input` (`CAT-008`) and popup `Select` (`CAT-011`) families. |
