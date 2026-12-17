# EVRA UI Design Standards

- Preserve all `155` canonical component IDs (`EVRA-COMP-001`–`155`) across `8` domains (`18/34/11/24/14/13/18/23`), `35/33/87` architectures (`EVRA-ADR-003`), and `136/15/4` platform splits (`EVRA-DOC-151`).
- Enforce all `4` `WEB_ONLY` exclusions (`EVRA-COMP-120 Kbd`, `146 SkipLink`, `149 ClientOnly`, `151 ThemeInitScript`) on React Native artboards.
- Preserve all `8` canonical Pilot anchors (`001 Box`, `011 Button`, `025 Input`, `039 Select`, `077 Table`, `096 Dialog`, `115 Calendar`, `137 Portal`).
- Use canonical full-word token identifiers from `EVRA-DOC-588`–`615` (enforce `DES-PROP-010` `4.35:1` subtle-surface guard and `DES-PROP-006` chart pattern fills).
- Never modify frozen Phase 03 (`dbf28327`), approved Phase 05 (`EVRA-DOC-587`–`624`), accepted ADRs (`EVRA-ADR-001`–`011`), or `v0.3.0` component specifications (`EVRA-COMP-001`–`155`).
- Keep `M057-RUN-01`–`04` strictly `NOT_TESTED` and `M05.9` runtime implementation strictly `NOT AUTHORIZED`.
