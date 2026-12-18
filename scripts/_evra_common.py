#!/usr/bin/env python3
"""Shared Python 3 stdlib helpers for EVRA UI Figma design & verification validators."""
from __future__ import annotations

import csv
import hashlib
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

EVRA_DOC_008_FIELDS = [
    "Document ID", "Title", "Version", "Status", "Created Date",
    "Updated Date", "Owner", "Reviewer", "Purpose", "Scope", "Related Documents",
]
PILOT_SHORT_IDS = ("001", "011", "025", "039", "077", "096", "115", "137")
WEB_ONLY_IDS = ("120", "146", "149", "151")
DOMAIN_SPECS = {
    "01-foundation": (1, 18, 18),
    "02-forms": (19, 52, 34),
    "03-navigation": (53, 63, 11),
    "04-data-display": (64, 87, 24),
    "05-feedback": (88, 101, 14),
    "06-advanced-layout": (102, 114, 13),
    "07-specialized": (115, 132, 18),
    "08-infrastructure": (133, 155, 23),
}
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
PLACEHOLDER_RE = re.compile(r"\b(?:TBD|TODO|FIXME|PLACEHOLDER)\b", re.I)
HEX_RE = re.compile(r"#(?:[0-9A-Fa-f]{6})\b")


def find_workspace_root(start: Path | None = None) -> Path:
    cur = (start or Path.cwd()).resolve()
    for candidate in (cur, *cur.parents):
        if (candidate / ".flowpilot" / "project.yaml").is_file():
            return candidate
    return cur


def check_evra_doc_metadata(md_path: Path, workspace: Path) -> list[str]:
    errs: list[str] = []
    if not md_path.is_file() or md_path.stat().st_size == 0:
        return [f"Missing or empty file: {md_path}"]
    text = md_path.read_text(encoding="utf-8")
    for field in EVRA_DOC_008_FIELDS:
        if f"**{field}**" not in text:
            errs.append(f"{md_path.name}: missing metadata field '{field}'")
    if "## Change History" not in text:
        errs.append(f"{md_path.name}: missing '## Change History'")
    errs.extend(check_markdown_links(md_path, workspace))
    return errs


def check_markdown_links(md_path: Path, workspace: Path) -> list[str]:
    errs: list[str] = []
    ws_resolved = workspace.resolve()
    text = md_path.read_text(encoding="utf-8")
    for link in re.findall(r"\[[^\]]+\]\(([^)]+)\)", text):
        if link.startswith(("http://", "https://", "mailto:", "#")):
            continue
        path_only = link.split("#", 1)[0].strip()
        if not path_only:
            continue
        target = (md_path.parent / path_only).resolve()
        if not str(target).startswith(str(ws_resolved)):
            errs.append(f"{md_path.name}: escaping link '{link}'")
        elif not target.exists():
            errs.append(f"{md_path.name}: broken link '{link}'")
    return errs


def load_approved_hex_palette(workspace: Path) -> set[str]:
    p = workspace / "docs" / "05-foundation" / "01-COLOR-PALETTE-AND-SEMANTIC-TOKENS.md"
    if not p.is_file():
        return set()
    return {h.upper() for h in HEX_RE.findall(p.read_text(encoding="utf-8"))}


def verify_svg_file(svg_path: Path, allowed_hexes: set[str]) -> list[str]:
    errs: list[str] = []
    if not svg_path.is_file() or svg_path.stat().st_size == 0:
        return [f"Missing or empty SVG: {svg_path}"]
    raw = svg_path.read_text(encoding="utf-8")
    if "var(--" in raw or "<script" in raw.lower() or "<foreignobject" in raw.lower():
        errs.append(f"{svg_path.name}: forbidden var(--*), <script>, or <foreignObject>")
    try:
        root = ET.fromstring(raw)
    except ET.ParseError as exc:
        return [f"{svg_path.name}: XML parse error: {exc}"]
    if not root.attrib.get("viewBox"):
        errs.append(f"{svg_path.name}: missing SVG viewBox")
    if allowed_hexes:
        used = {h.upper() for h in HEX_RE.findall(raw)}
        bad = sorted(used - allowed_hexes)
        if bad:
            errs.append(f"{svg_path.name}: unapproved hex colors {bad[:5]}")
    return errs


def verify_png_file(png_path: Path) -> list[str]:
    if not png_path.is_file():
        return [f"Missing PNG: {png_path}"]
    data = png_path.read_bytes()
    if len(data) < 24 or not data.startswith(PNG_MAGIC):
        return [f"Invalid or corrupt PNG header: {png_path}"]
    return []


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def check_evidence_dir(ev_dir: Path, workspace: Path, require_pngs: bool = True) -> list[str]:
    errs: list[str] = []
    if not ev_dir.is_dir():
        return [f"Missing evidence directory: {ev_dir}"]
    md_files = list(ev_dir.glob("*.md"))
    if not md_files:
        return [f"No review/evidence Markdown file inside {ev_dir}"]
    for md in md_files:
        errs.extend(check_markdown_links(md, workspace))
        txt = md.read_text(encoding="utf-8")
        if PLACEHOLDER_RE.search(txt):
            errs.append(f"{md.name}: contains unresolved placeholder (TBD/TODO/FIXME/PLACEHOLDER)")
    if require_pngs:
        pngs = list(ev_dir.rglob("*.png"))
        if not pngs:
            errs.append(f"No PNG screenshots found in {ev_dir}")
        for png in pngs:
            errs.extend(verify_png_file(png))
    return errs


def domain_expected_ids(domain_key: str) -> list[str]:
    start, end, _ = DOMAIN_SPECS[domain_key]
    return [f"EVRA-COMP-{i:03d}" for i in range(start, end + 1)]


def validate_manifest_json(manifest_path: Path, workspace: Path) -> list[str]:
    errs: list[str] = []
    if not manifest_path.is_file():
        return [f"Missing manifest JSON: {manifest_path}"]
    try:
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"Invalid JSON in {manifest_path}: {exc}"]
    allowed_hex = load_approved_hex_palette(workspace)
    assets = data.get("assets", []) if isinstance(data, dict) else []
    if not assets:
        return [f"{manifest_path.name}: no 'assets' entries present"]
    for item in assets:
        rel = item.get("path") or item.get("file")
        if not rel:
            errs.append(f"{manifest_path.name}: asset entry missing 'path'")
            continue
        fpath = (workspace / rel).resolve()
        if not str(fpath).startswith(str(workspace.resolve())) or not fpath.is_file():
            errs.append(f"{manifest_path.name}: missing asset '{rel}'")
            continue
        exp_sha = item.get("sha256")
        if exp_sha and sha256_file(fpath).lower() != str(exp_sha).lower():
            errs.append(f"{manifest_path.name}: SHA-256 mismatch on '{rel}'")
        if fpath.suffix.lower() == ".svg":
            errs.extend(verify_svg_file(fpath, allowed_hex))
        elif fpath.suffix.lower() == ".png":
            errs.extend(verify_png_file(fpath))
    return errs


def validate_155_csv(csv_path: Path) -> list[str]:
    errs: list[str] = []
    if not csv_path.is_file():
        return [f"Missing CSV: {csv_path}"]
    with csv_path.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    if len(rows) != 155:
        errs.append(f"{csv_path.name}: expected 155 rows, found {len(rows)}")
    seen: set[str] = set()
    for idx, row in enumerate(rows, 1):
        cid = (row.get("comp_id") or row.get("component_id") or row.get("id") or "").strip()
        if not re.fullmatch(r"EVRA-COMP-\d{3}", cid) or cid in seen:
            errs.append(f"{csv_path.name} row {idx}: invalid/duplicate ID '{cid}'")
        seen.add(cid)
    return errs
