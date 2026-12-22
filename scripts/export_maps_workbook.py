"""Ekspor daftar tempat kuliner dari src/content/places/*.md menjadi workbook Excel (.xlsx)
untuk keperluan cross-check data dan pengisian manual tautan Google Maps.

Fitur workbook:
- Sheet 1 ("Daftar Tempat"): 74 entri saat ini + slot siap isi hingga baris 500 (kapasitas 499 tempat).
- Sheet 2 ("Cabang Tambahan"): 7 entri multi-cabang awal + slot siap isi hingga baris 300.
- Sheet 3 ("Ringkasan & Panduan"): dasbor progres otomatis, panduan pengisian, dan tabel referensi dropdown.
- Tanpa dependensi eksternal (hanya Python standard library).

Jalankan dari root repo:
  python scripts/export_maps_workbook.py
"""
from __future__ import annotations

import json
import re
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
PLACES_DIR = ROOT / "src" / "content" / "places"
OUTPUT_XLSX = ROOT / "data" / "kuliner_bandung_maps_crosscheck.xlsx"

MAX_PLACE_ROW = 500      # baris 2..500 -> kapasitas 499 tempat
MAX_BRANCH_ROW = 300     # baris 2..300 -> kapasitas 299 baris cabang tambahan

CATEGORIES = [
    ("mie-miean", "Mie-Miean", "Mie ayam, bakmi, yamin, mie baso, lomie, ramen, cuanki"),
    ("bakso-baso-tahu", "Bakso, Baso Tahu & Kawan-Kawan", "Baso tahu dan batagor"),
    ("sate-satean", "Sate-Satean", "Aneka sate termasuk sate Padang"),
    ("soto-sop", "Soto, Sop, dan Kolega", "Soto Bandung, soto tendaan, sop konro, kuah hangat"),
    ("nasi-teman", "Nasi dan Temen-temennya", "Nasgor bistik, ayam, bebek, pecel ayam, perkedel, seafood"),
    ("jajanan-cemilan", "Jajanan & Camilan", "Pempek, taiyaki, cokelat lokal, sekoteng"),
    ("western-mancanegara", "Western & Mancanegara", "Burger, pizza, makanan mancanegara"),
    ("roti-kue-pastry", "Roti, Kue, dan Pastry", "Roti jadul, bakery, cheesecake, pastry, bolen"),
    ("kopi-teh", "Kopi dan Teh", "Kedai kopi sarapan, pabrik kopi, coffee shop, roastery, teh"),
]
CATEGORY_ORDER = {cid: idx for idx, (cid, _, _) in enumerate(CATEGORIES)}

ALLOWED_REGIONS = [
    "Kota Bandung",
    "Kabupaten Bandung",
    "Kabupaten Bandung Barat",
    "Kota Cimahi",
    "Kabupaten Sumedang",
]

TAGS = [
    ("multi-cabang", "Banyak cabang"),
    ("tendaan", "Tendaan / kaki lima"),
    ("masuk-gang", "Masuk gang"),
    ("pujasera", "Pujasera"),
    ("sarapan-pagi", "Buka pagi"),
    ("oleh-oleh", "Oleh-oleh"),
    ("ada-cerita", "Ada review panjang"),
]

YES_NO = ["Ya", "Tidak"]
LOCATION_STATUSES = ["unverified", "partially_verified", "verified"]
CONTENT_STATUSES = ["draft", "needs_review", "published"]


def parse_scalar(raw: str):
    raw = raw.strip()
    if raw == "true":
        return True
    if raw == "false":
        return False
    if raw == "null":
        return None
    if raw == "[]":
        return []
    if raw.startswith('"') and raw.endswith('"'):
        return json.loads(raw)
    if re.fullmatch(r"-?\d+", raw):
        return int(raw)
    return raw


def parse_place_frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.S)
    if not m:
        raise ValueError(f"Frontmatter tidak ditemukan di {path}")
    lines = m.group(1).splitlines()

    data: dict = {}
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        key_match = re.match(r"^([A-Za-z0-9_]+):(.*)$", line)
        if not key_match:
            i += 1
            continue
        key = key_match.group(1)
        rest = key_match.group(2).strip()
        if rest != "":
            data[key] = parse_scalar(rest)
            i += 1
            continue

        # Nested list or object
        i += 1
        items = []
        obj = {}
        is_list = False
        while i < len(lines) and (lines[i].startswith("  ") or not lines[i].strip()):
            sub = lines[i]
            if not sub.strip():
                i += 1
                continue
            if sub.startswith("  - "):
                is_list = True
                val_part = sub[4:].strip()
                # Check if list of objects (e.g. mapsLinks)
                obj_match = re.match(r"^([A-Za-z0-9_]+):(.*)$", val_part)
                if obj_match:
                    item_obj = {obj_match.group(1): parse_scalar(obj_match.group(2))}
                    i += 1
                    while i < len(lines) and lines[i].startswith("    "):
                        kv = re.match(r"^\s+([A-Za-z0-9_]+):(.*)$", lines[i])
                        if kv:
                            item_obj[kv.group(1)] = parse_scalar(kv.group(2))
                        i += 1
                    items.append(item_obj)
                else:
                    items.append(parse_scalar(val_part))
                    i += 1
            else:
                kv = re.match(r"^\s+([A-Za-z0-9_]+):(.*)$", sub)
                if kv:
                    obj[kv.group(1)] = parse_scalar(kv.group(2))
                i += 1
        data[key] = items if is_list else obj

    return data


def load_places() -> list[dict]:
    places = [parse_place_frontmatter(p) for p in sorted(PLACES_DIR.glob("*.md"))]
    places.sort(
        key=lambda item: (
            CATEGORY_ORDER.get(item.get("category", ""), 99),
            str(item.get("name", "")).lower(),
        )
    )
    return places


def col_letter(idx: int) -> str:
    """1-based column index to Excel column letters (1 -> A, 27 -> AA)."""
    out = []
    while idx > 0:
        idx, rem = divmod(idx - 1, 26)
        out.append(chr(65 + rem))
    return "".join(reversed(out))


def xml_str_cell(ref: str, value: str, style: int) -> str:
    if value == "":
        return f'<c r="{ref}" s="{style}"/>'
    needs_preserve = value.startswith(" ") or value.endswith(" ") or "\n" in value
    attr = ' xml:space="preserve"' if needs_preserve else ""
    return f'<c r="{ref}" s="{style}" t="inlineStr"><is><t{attr}>{escape(value)}</t></is></c>'


def xml_num_cell(ref: str, value: int | float, style: int) -> str:
    return f'<c r="{ref}" s="{style}"><v>{value}</v></c>'


def xml_formula_cell(ref: str, formula: str, style: int, cached=None) -> str:
    f_xml = f"<f>{escape(formula)}</f>"
    if cached is None:
        return f'<c r="{ref}" s="{style}">{f_xml}</c>'
    if isinstance(cached, (int, float)):
        return f'<c r="{ref}" s="{style}">{f_xml}<v>{cached}</v></c>'
    return f'<c r="{ref}" s="{style}" t="str">{f_xml}<v>{escape(str(cached))}</v></c>'


def build_styles_xml() -> str:
    """Bangun xl/styles.xml dengan palet hangat yang rapi dan nyaman dibaca."""
    # Font indices:
    # 0: default body (10pt dark espresso #2A211C)
    # 1: header bold white (10pt #FFFFFF)
    # 2: title bold espresso (14pt #2A211C)
    # 3: section subtitle bold (11pt #6B3410)
    # 4: muted italic/reference (10pt #5E524B)
    # 5: bold body (10pt #2A211C)
    # 6: input accent bold (10pt #7C2D12)
    fonts = """
    <font><sz val="10"/><color rgb="FF2A211C"/><name val="Calibri"/></font>
    <font><b/><sz val="10"/><color rgb="FFFFFFFF"/><name val="Calibri"/></font>
    <font><b/><sz val="14"/><color rgb="FF2A211C"/><name val="Calibri"/></font>
    <font><b/><sz val="11"/><color rgb="FF7C2D12"/><name val="Calibri"/></font>
    <font><sz val="10"/><color rgb="FF5E524B"/><name val="Calibri"/></font>
    <font><b/><sz val="10"/><color rgb="FF2A211C"/><name val="Calibri"/></font>
    <font><b/><sz val="10"/><color rgb="FF7C2D12"/><name val="Calibri"/></font>
    """

    # Fill indices (0=none and 1=gray125 REQUIRED by Excel):
    # 2: Header dark warm brown (#5C3A21)
    # 3: Header input-column terracotta (#9A3412)
    # 4: Soft cream input highlight (#FFFBEB)
    # 5: Soft sand reference column (#F7F3EE)
    # 6: Soft mint status/formula (#F0FDF4)
    # 7: White (#FFFFFF)
    # 8: Dashboard card header (#FDE68A)
    # 9: Alternate light warm row (#FCFBF9)
    fills = """
    <fill><patternFill patternType="none"/></fill>
    <fill><patternFill patternType="gray125"/></fill>
    <fill><patternFill patternType="solid"><fgColor rgb="FF5C3A21"/><bgColor indexed="64"/></patternFill></fill>
    <fill><patternFill patternType="solid"><fgColor rgb="FF9A3412"/><bgColor indexed="64"/></patternFill></fill>
    <fill><patternFill patternType="solid"><fgColor rgb="FFFFFBEB"/><bgColor indexed="64"/></patternFill></fill>
    <fill><patternFill patternType="solid"><fgColor rgb="FFF5F0EA"/><bgColor indexed="64"/></patternFill></fill>
    <fill><patternFill patternType="solid"><fgColor rgb="FFF0FDF4"/><bgColor indexed="64"/></patternFill></fill>
    <fill><patternFill patternType="solid"><fgColor rgb="FFFFFFFF"/><bgColor indexed="64"/></patternFill></fill>
    <fill><patternFill patternType="solid"><fgColor rgb="FFFDE68A"/><bgColor indexed="64"/></patternFill></fill>
    <fill><patternFill patternType="solid"><fgColor rgb="FFFCFBF9"/><bgColor indexed="64"/></patternFill></fill>
    """

    # Border indices:
    # 0: none
    # 1: thin warm gray (#D6CFC7) all sides
    # 2: header border (bottom medium #3E2723, others thin #7C5C43)
    borders = """
    <border><left/><right/><top/><bottom/><diagonal/></border>
    <border>
      <left style="thin"><color rgb="FFD6CFC7"/></left>
      <right style="thin"><color rgb="FFD6CFC7"/></right>
      <top style="thin"><color rgb="FFD6CFC7"/></top>
      <bottom style="thin"><color rgb="FFD6CFC7"/></bottom>
      <diagonal/>
    </border>
    <border>
      <left style="thin"><color rgb="FF7C5C43"/></left>
      <right style="thin"><color rgb="FF7C5C43"/></right>
      <top style="thin"><color rgb="FF7C5C43"/></top>
      <bottom style="medium"><color rgb="FF2A211C"/></bottom>
      <diagonal/>
    </border>
    """

    # cellXfs (style indices):
    # 0: default
    # 1: header standard (dark brown, bold white, centered wrap)
    # 2: header input column (terracotta, bold white, centered wrap)
    # 3: body text left wrap (white)
    # 4: body text center (white)
    # 5: body muted reference left wrap (soft sand)
    # 6: body input cell left wrap (soft cream)
    # 7: body input cell center (soft cream)
    # 8: formula/status cell center (soft mint)
    # 9: number center (white)
    # 10: title (14pt bold, no border)
    # 11: section heading (11pt terracotta bold, no border)
    # 12: guide body text wrap (no border)
    # 13: dashboard metric label (bold, soft sand, border)
    # 14: dashboard metric value (bold accent, soft cream, center, border)
    # 15: reference table header (warm brown, bold white)
    cell_xfs = """
    <xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/>
    <xf numFmtId="0" fontId="1" fillId="2" borderId="2" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment horizontal="center" vertical="center" wrapText="1"/></xf>
    <xf numFmtId="0" fontId="1" fillId="3" borderId="2" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment horizontal="center" vertical="center" wrapText="1"/></xf>
    <xf numFmtId="0" fontId="0" fillId="7" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment horizontal="left" vertical="top" wrapText="1"/></xf>
    <xf numFmtId="0" fontId="0" fillId="7" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment horizontal="center" vertical="top" wrapText="1"/></xf>
    <xf numFmtId="0" fontId="4" fillId="5" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment horizontal="left" vertical="top" wrapText="1"/></xf>
    <xf numFmtId="0" fontId="0" fillId="4" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment horizontal="left" vertical="top" wrapText="1"/></xf>
    <xf numFmtId="0" fontId="0" fillId="4" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment horizontal="center" vertical="top" wrapText="1"/></xf>
    <xf numFmtId="0" fontId="5" fillId="6" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment horizontal="center" vertical="top" wrapText="1"/></xf>
    <xf numFmtId="0" fontId="4" fillId="9" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment horizontal="center" vertical="top"/></xf>
    <xf numFmtId="0" fontId="2" fillId="0" borderId="0" xfId="0" applyFont="1" applyAlignment="1"><alignment horizontal="left" vertical="center"/></xf>
    <xf numFmtId="0" fontId="3" fillId="0" borderId="0" xfId="0" applyFont="1" applyAlignment="1"><alignment horizontal="left" vertical="center"/></xf>
    <xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0" applyFont="1" applyAlignment="1"><alignment horizontal="left" vertical="top" wrapText="1"/></xf>
    <xf numFmtId="0" fontId="5" fillId="5" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment horizontal="left" vertical="center" wrapText="1"/></xf>
    <xf numFmtId="0" fontId="6" fillId="4" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment horizontal="center" vertical="center"/></xf>
    <xf numFmtId="0" fontId="1" fillId="2" borderId="2" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment horizontal="left" vertical="center" wrapText="1"/></xf>
    """

    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">
  <fonts count="7">{fonts}</fonts>
  <fills count="10">{fills}</fills>
  <borders count="3">{borders}</borders>
  <cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>
  <cellXfs count="16">{cell_xfs}</cellXfs>
  <cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles>
</styleSheet>
"""


def build_places_sheet_xml(places: list[dict]) -> str:
    # Column definitions: (header, width, is_input_header)
    columns = [
        ("No", 6, False),
        ("ID / Slug\n(opsional utk baru)", 24, False),
        ("Nama Tempat", 28, True),
        ("Kategori", 22, True),
        ("Area Usulan\n(Sistem)", 18, False),
        ("Area Populer\n(Final)", 20, True),
        ("Wilayah\n(Kota / Kab)", 24, True),
        ("Catatan Lokasi Awal\n(Referensi)", 32, False),
        ("Alamat Singkat\n(Opsional)", 28, True),
        ("Multi-\nCabang?", 12, True),
        ("Label Cabang Utama\n(Opsional)", 20, True),
        ("Link Google Maps (Utama)\nhttps://...", 42, True),
        ("Validasi Link\n(Otomatis)", 22, False),
        ("Sudah\nDicoba?", 11, True),
        ("Status\nCross-Check", 18, True),
        ("Siap\nTayang?", 15, True),
        ("Tag Karakter\n(pisah koma)", 24, True),
        ("Jenis Makanan / Menu\n(pisah koma)", 24, True),
        ("Catatan Sumber / Audit\n(Referensi)", 36, False),
        ("Catatan Pribadi / Koreksi\n(Opsional)", 32, True),
    ]

    cols_xml = "\n".join(
        f'    <col min="{i}" max="{i}" width="{w}" customWidth="1"/>'
        for i, (_, w, _) in enumerate(columns, start=1)
    )

    rows_xml: list[str] = []

    # Header row (row 1)
    header_cells = [
        xml_str_cell(f"{col_letter(i)}1", title, 2 if is_input else 1)
        for i, (title, _, is_input) in enumerate(columns, start=1)
    ]
    rows_xml.append(f'    <row r="1" ht="34" customHeight="1">{"".join(header_cells)}</row>')

    # Existing 74 entries (rows 2..75)
    for idx, p in enumerate(places, start=1):
        r = idx + 1
        maps_links = p.get("mapsLinks") or []
        first_label = maps_links[0].get("label", "") if maps_links else ""
        first_url = maps_links[0].get("url", "") if maps_links else ""
        if not first_url:
            cached_val = "Belum diisi"
        elif first_url.strip().startswith("https://"):
            cached_val = "OK (https)"
        else:
            cached_val = "Cek lagi: harus https://"

        val_formula = (
            f'IF(L{r}="","Belum diisi",'
            f'IF(LEFT(TRIM(L{r}),8)="https://","OK (https)","Cek lagi: harus https://"))'
        )

        cells = [
            xml_num_cell(f"A{r}", idx, 9),
            xml_str_cell(f"B{r}", str(p.get("id", "")), 5),
            xml_str_cell(f"C{r}", str(p.get("name", "")), 3),
            xml_str_cell(f"D{r}", str(p.get("category", "")), 4),
            xml_str_cell(f"E{r}", ", ".join(p.get("proposedArea") or []), 5),
            xml_str_cell(f"F{r}", ", ".join(p.get("area") or []), 6),
            xml_str_cell(f"G{r}", str(p.get("cityOrRegency") or ""), 7),
            xml_str_cell(f"H{r}", str(p.get("locationNoteRaw") or ""), 5),
            xml_str_cell(f"I{r}", str(p.get("addressText") or ""), 6),
            xml_str_cell(f"J{r}", "Ya" if p.get("hasMultipleBranches") else "Tidak", 7),
            xml_str_cell(f"K{r}", str(first_label), 6),
            xml_str_cell(f"L{r}", str(first_url), 6),
            xml_formula_cell(f"M{r}", val_formula, 8, cached_val),
            xml_str_cell(f"N{r}", "Ya" if p.get("visited", True) else "Tidak", 7),
            xml_str_cell(f"O{r}", str(p.get("locationStatus", "unverified")), 7),
            xml_str_cell(f"P{r}", str(p.get("contentStatus", "needs_review")), 7),
            xml_str_cell(f"Q{r}", ", ".join(p.get("tags") or []), 3),
            xml_str_cell(f"R{r}", ", ".join(p.get("foodTypes") or []), 3),
            xml_str_cell(f"S{r}", " | ".join(p.get("sourceNotes") or []), 5),
            xml_str_cell(f"T{r}", str(p.get("personalNote") or ""), 6),
        ]
        rows_xml.append(f'    <row r="{r}">{"".join(cells)}</row>')

    # Pre-formatted empty rows for future additions (rows 76..500)
    start_new_row = len(places) + 2
    for r in range(start_new_row, MAX_PLACE_ROW + 1):
        no_formula = f'IF(C{r}<>"",ROW()-1,"")'
        val_formula = (
            f'IF(C{r}="","",IF(L{r}="","Belum diisi",'
            f'IF(LEFT(TRIM(L{r}),8)="https://","OK (https)","Cek lagi: harus https://")))'
        )
        cells = [
            xml_formula_cell(f"A{r}", no_formula, 9, ""),
            xml_str_cell(f"B{r}", "", 5),
            xml_str_cell(f"C{r}", "", 3),
            xml_str_cell(f"D{r}", "", 4),
            xml_str_cell(f"E{r}", "", 5),
            xml_str_cell(f"F{r}", "", 6),
            xml_str_cell(f"G{r}", "", 7),
            xml_str_cell(f"H{r}", "", 5),
            xml_str_cell(f"I{r}", "", 6),
            xml_str_cell(f"J{r}", "", 7),
            xml_str_cell(f"K{r}", "", 6),
            xml_str_cell(f"L{r}", "", 6),
            xml_formula_cell(f"M{r}", val_formula, 8, ""),
            xml_str_cell(f"N{r}", "", 7),
            xml_str_cell(f"O{r}", "", 7),
            xml_str_cell(f"P{r}", "", 7),
            xml_str_cell(f"Q{r}", "", 3),
            xml_str_cell(f"R{r}", "", 3),
            xml_str_cell(f"S{r}", "", 5),
            xml_str_cell(f"T{r}", "", 6),
        ]
        rows_xml.append(f'    <row r="{r}">{"".join(cells)}</row>')

    ref_sheet = "'Ringkasan &amp; Panduan'"
    validations = f"""  <dataValidations count="6">
    <dataValidation type="list" allowBlank="1" showInputMessage="1" showErrorMessage="1" sqref="D2:D{MAX_PLACE_ROW}">
      <formula1>{ref_sheet}!$E$4:$E$12</formula1>
    </dataValidation>
    <dataValidation type="list" allowBlank="1" showInputMessage="1" showErrorMessage="1" sqref="G2:G{MAX_PLACE_ROW}">
      <formula1>{ref_sheet}!$E$16:$E$20</formula1>
    </dataValidation>
    <dataValidation type="list" allowBlank="1" showInputMessage="1" showErrorMessage="1" sqref="J2:J{MAX_PLACE_ROW}">
      <formula1>{ref_sheet}!$E$24:$E$25</formula1>
    </dataValidation>
    <dataValidation type="list" allowBlank="1" showInputMessage="1" showErrorMessage="1" sqref="N2:N{MAX_PLACE_ROW}">
      <formula1>{ref_sheet}!$E$24:$E$25</formula1>
    </dataValidation>
    <dataValidation type="list" allowBlank="1" showInputMessage="1" showErrorMessage="1" sqref="O2:O{MAX_PLACE_ROW}">
      <formula1>{ref_sheet}!$E$29:$E$31</formula1>
    </dataValidation>
    <dataValidation type="list" allowBlank="1" showInputMessage="1" showErrorMessage="1" sqref="P2:P{MAX_PLACE_ROW}">
      <formula1>{ref_sheet}!$E$35:$E$37</formula1>
    </dataValidation>
  </dataValidations>"""

    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">
  <sheetViews>
    <sheetView tabSelected="1" workbookViewId="0">
      <pane xSplit="3" ySplit="1" topLeftCell="D2" activePane="bottomRight" state="frozen"/>
    </sheetView>
  </sheetViews>
  <sheetFormatPr defaultRowHeight="20"/>
  <cols>
{cols_xml}
  </cols>
  <sheetData>
{chr(10).join(rows_xml)}
  </sheetData>
  <autoFilter ref="A1:T{MAX_PLACE_ROW}"/>
{validations}
  <pageMargins left="0.5" right="0.5" top="0.7" bottom="0.7" header="0.3" footer="0.3"/>
</worksheet>
"""


def build_branches_sheet_xml(places: list[dict]) -> str:
    columns = [
        ("ID / Slug Tempat\n(sama dgn Sheet 1)", 26, True),
        ("Nama Tempat\n(Otomatis dari ID)", 28, False),
        ("Label Cabang\n(mis. Cabang Braga)", 24, True),
        ("Link Google Maps Cabang\nhttps://...", 44, True),
        ("Validasi Link\n(Otomatis)", 22, False),
        ("Terverifikasi?", 15, True),
        ("Catatan Cabang\n(Opsional)", 32, True),
    ]
    cols_xml = "\n".join(
        f'    <col min="{i}" max="{i}" width="{w}" customWidth="1"/>'
        for i, (_, w, _) in enumerate(columns, start=1)
    )

    rows_xml: list[str] = []
    header_cells = [
        xml_str_cell(f"{col_letter(i)}1", title, 2 if is_input else 1)
        for i, (title, _, is_input) in enumerate(columns, start=1)
    ]
    rows_xml.append(f'    <row r="1" ht="34" customHeight="1">{"".join(header_cells)}</row>')

    # Pre-seed 7 multi-branch places as helpful starter rows
    multi_places = [p for p in places if p.get("hasMultipleBranches")]

    for r in range(2, MAX_BRANCH_ROW + 1):
        idx = r - 2
        if idx < len(multi_places):
            place_id = str(multi_places[idx]["id"])
            cached_name = str(multi_places[idx]["name"])
            cached_val = "Belum diisi"
            verif_default = "Tidak"
        else:
            place_id = ""
            cached_name = ""
            cached_val = ""
            verif_default = ""

        name_formula = (
            f'IF(A{r}="","",IFERROR(INDEX(\'Daftar Tempat\'!$C$2:$C${MAX_PLACE_ROW},'
            f'MATCH(A{r},\'Daftar Tempat\'!$B$2:$B${MAX_PLACE_ROW},0)),"ID belum ditemukan"))'
        )
        val_formula = (
            f'IF(A{r}="","",IF(D{r}="","Belum diisi",'
            f'IF(LEFT(TRIM(D{r}),8)="https://","OK (https)","Cek lagi: harus https://")))'
        )

        cells = [
            xml_str_cell(f"A{r}", place_id, 6),
            xml_formula_cell(f"B{r}", name_formula, 5, cached_name),
            xml_str_cell(f"C{r}", "", 6),
            xml_str_cell(f"D{r}", "", 6),
            xml_formula_cell(f"E{r}", val_formula, 8, cached_val),
            xml_str_cell(f"F{r}", verif_default, 7),
            xml_str_cell(f"G{r}", "", 6),
        ]
        rows_xml.append(f'    <row r="{r}">{"".join(cells)}</row>')

    ref_sheet = "'Ringkasan &amp; Panduan'"
    validations = f"""  <dataValidations count="1">
    <dataValidation type="list" allowBlank="1" showInputMessage="1" showErrorMessage="1" sqref="F2:F{MAX_BRANCH_ROW}">
      <formula1>{ref_sheet}!$E$24:$E$25</formula1>
    </dataValidation>
  </dataValidations>"""

    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">
  <sheetViews>
    <sheetView workbookViewId="0">
      <pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/>
    </sheetView>
  </sheetViews>
  <sheetFormatPr defaultRowHeight="20"/>
  <cols>
{cols_xml}
  </cols>
  <sheetData>
{chr(10).join(rows_xml)}
  </sheetData>
  <autoFilter ref="A1:G{MAX_BRANCH_ROW}"/>
{validations}
  <pageMargins left="0.5" right="0.5" top="0.7" bottom="0.7" header="0.3" footer="0.3"/>
</worksheet>
"""


def build_guide_sheet_xml(places: list[dict]) -> str:
    # Columns A..C: Dashboard & Guide; Column D: spacer; Columns E..G: Reference tables for dropdowns
    col_widths = [38, 18, 22, 4, 24, 30, 44]
    cols_xml = "\n".join(
        f'    <col min="{i}" max="{i}" width="{w}" customWidth="1"/>'
        for i, w in enumerate(col_widths, start=1)
    )

    total_places = len(places)
    # Build cell map by row number
    row_cells: dict[int, list[str]] = {}

    def put(r: int, xml_cell: str) -> None:
        row_cells.setdefault(r, []).append(xml_cell)

    # Left side: Title & Progress Dashboard (A1:B12)
    put(1, xml_str_cell("A1", "Direktori Kuliner Bandung Raya - Cross-Check & Google Maps", 10))
    put(3, xml_str_cell("A3", "RINGKASAN PROGRES (OTOMATIS)", 11))
    put(4, xml_str_cell("A4", "Indikator", 15))
    put(4, xml_str_cell("B4", "Jumlah", 1))

    metrics = [
        (5, "Total Tempat Terdaftar", f"COUNTA('Daftar Tempat'!C2:C{MAX_PLACE_ROW})", total_places),
        (6, "Link Maps Utama Terisi (OK https)", f'COUNTIF(\'Daftar Tempat\'!M2:M{MAX_PLACE_ROW},"OK (https)")', 0),
        (7, "Link Maps Utama Belum Diisi", f'COUNTIF(\'Daftar Tempat\'!M2:M{MAX_PLACE_ROW},"Belum diisi")', total_places),
        (8, "Link Maps Utama Perlu Dicek", f'COUNTIF(\'Daftar Tempat\'!M2:M{MAX_PLACE_ROW},"Cek lagi: harus https://")', 0),
        (9, "Area Populer (Final) Terisi", f"COUNTA('Daftar Tempat'!F2:F{MAX_PLACE_ROW})", 0),
        (10, "Status Cross-Check: verified", f'COUNTIF(\'Daftar Tempat\'!O2:O{MAX_PLACE_ROW},"verified")', 0),
        (11, "Siap Tayang: published", f'COUNTIF(\'Daftar Tempat\'!P2:P{MAX_PLACE_ROW},"published")', 0),
        (12, "Link Cabang Tambahan Terisi (OK https)", f'COUNTIF(\'Cabang Tambahan\'!E2:E{MAX_BRANCH_ROW},"OK (https)")', 0),
    ]
    for r, label, formula, cached in metrics:
        put(r, xml_str_cell(f"A{r}", label, 13))
        put(r, xml_formula_cell(f"B{r}", formula, 14, cached))

    # Left side: Guide (A14:C32)
    put(14, xml_str_cell("A14", "PANDUAN PENGISIAN", 11))
    guide_lines = [
        "1. Kolom berlatar krem (oranye muda) adalah kolom utama untuk diisi / dikoreksi.",
        "2. Kolom berlatar abu-abu lembut adalah data referensi dari audit awal (boleh dilihat sebagai patokan).",
        "3. Link Google Maps wajib diawali https:// (misal https://maps.app.goo.gl/...). Kolom 'Validasi Link' akan otomatis berubah menjadi 'OK (https)'.",
        "4. Untuk tempat dengan banyak cabang (kolom Multi-Cabang = Ya): isi 1 cabang utama di Sheet 'Daftar Tempat', lalu tambahkan cabang lainnya di Sheet 'Cabang Tambahan' memakai ID / Slug yang sama.",
        "5. Cara menambah tempat baru: langsung ketik di baris kosong paling bawah pada Sheet 'Daftar Tempat' (mulai baris 76). Nomor urut, dropdown, dan validasi link sudah disiapkan otomatis sampai baris 500.",
        "6. Untuk tempat baru, kolom 'ID / Slug' boleh dikosongkan dulu (nanti dibuat otomatis saat sinkronisasi ke proyek).",
        "7. Jika suatu tempat sudah selesai dicek dan link Maps-nya valid, ubah 'Status Cross-Check' ke verified dan 'Siap Tayang?' ke published.",
        "8. Catatan aturan proyek: jangan mengubah/menghapus baris header (baris 1) supaya file ini bisa langsung diimpor kembali ke src/content/places/*.md tanpa kerja ulang.",
    ]
    for offset, text in enumerate(guide_lines):
        put(15 + offset, xml_str_cell(f"A{15 + offset}", text, 12))

    # Right side: Reference Tables (E..G)
    # Categories at E4:E12
    put(3, xml_str_cell("E3", "ID Kategori", 15))
    put(3, xml_str_cell("F3", "Nama Kategori", 15))
    put(3, xml_str_cell("G3", "Cakupan", 15))
    for idx, (cid, cname, desc) in enumerate(CATEGORIES, start=4):
        put(idx, xml_str_cell(f"E{idx}", cid, 3))
        put(idx, xml_str_cell(f"F{idx}", cname, 3))
        put(idx, xml_str_cell(f"G{idx}", desc, 5))

    # Regions at E16:E20
    put(15, xml_str_cell("E15", "Wilayah (Kota/Kab)", 15))
    put(15, xml_str_cell("F15", "Catatan", 15))
    for idx, reg in enumerate(ALLOWED_REGIONS, start=16):
        note = "Cakupan aktif" if reg != "Kabupaten Sumedang" else "Masih ditunda (belum bisa published)"
        put(idx, xml_str_cell(f"E{idx}", reg, 3))
        put(idx, xml_str_cell(f"F{idx}", note, 5))

    # Yes/No at E24:E25
    put(23, xml_str_cell("E23", "Pilihan Ya / Tidak", 15))
    for idx, val in enumerate(YES_NO, start=24):
        put(idx, xml_str_cell(f"E{idx}", val, 4))

    # Location status at E29:E31
    put(28, xml_str_cell("E28", "Status Cross-Check", 15))
    put(28, xml_str_cell("F28", "Arti", 15))
    loc_meanings = [
        ("unverified", "Belum dicek / belum ada link Maps"),
        ("partially_verified", "Sebagian info sudah dicek"),
        ("verified", "Lokasi & link Maps sudah valid"),
    ]
    for idx, (val, meaning) in enumerate(loc_meanings, start=29):
        put(idx, xml_str_cell(f"E{idx}", val, 3))
        put(idx, xml_str_cell(f"F{idx}", meaning, 5))

    # Content status at E35:E37
    put(34, xml_str_cell("E34", "Status Tayang", 15))
    put(34, xml_str_cell("F34", "Arti", 15))
    content_meanings = [
        ("draft", "Masih konsep awal"),
        ("needs_review", "Menunggu cross-check / link Maps"),
        ("published", "Siap tayang di situs publik (wajib ada link https)"),
    ]
    for idx, (val, meaning) in enumerate(content_meanings, start=35):
        put(idx, xml_str_cell(f"E{idx}", val, 3))
        put(idx, xml_str_cell(f"F{idx}", meaning, 5))

    # Tags reference at E40:F46
    put(39, xml_str_cell("E39", "ID Tag Karakter", 15))
    put(39, xml_str_cell("F39", "Label Tag", 15))
    for idx, (tid, tlabel) in enumerate(TAGS, start=40):
        put(idx, xml_str_cell(f"E{idx}", tid, 3))
        put(idx, xml_str_cell(f"F{idx}", tlabel, 5))

    rows_xml = []
    for r in sorted(row_cells.keys()):
        ht = ""
        if r == 1:
            ht = ' ht="28" customHeight="1"'
        elif 15 <= r <= 22:
            ht = ' ht="34" customHeight="1"'
        rows_xml.append(f'    <row r="{r}"{ht}>{"".join(row_cells[r])}</row>')

    merges = [
        "A1:C1",
        "A3:C3",
        "A14:C14",
        *(f"A{r}:C{r}" for r in range(15, 23)),
    ]
    merge_xml = "\n".join(f'    <mergeCell ref="{m}"/>' for m in merges)

    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">
  <sheetViews>
    <sheetView workbookViewId="0"/>
  </sheetViews>
  <sheetFormatPr defaultRowHeight="20"/>
  <cols>
{cols_xml}
  </cols>
  <sheetData>
{chr(10).join(rows_xml)}
  </sheetData>
  <mergeCells count="{len(merges)}">
{merge_xml}
  </mergeCells>
  <pageMargins left="0.5" right="0.5" top="0.7" bottom="0.7" header="0.3" footer="0.3"/>
</worksheet>
"""


def build_workbook_package(places: list[dict], out_path: Path) -> None:
    content_types = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>
  <Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>
  <Override PartName="/xl/worksheets/sheet2.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>
  <Override PartName="/xl/worksheets/sheet3.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>
  <Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>
</Types>
"""

    root_rels = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/>
</Relationships>
"""

    workbook_xml = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
  <workbookPr defaultThemeVersion="166925"/>
  <bookViews>
    <workbookView xWindow="0" yWindow="0" windowWidth="22000" windowHeight="13000"/>
  </bookViews>
  <sheets>
    <sheet name="Daftar Tempat" sheetId="1" r:id="rId1"/>
    <sheet name="Cabang Tambahan" sheetId="2" r:id="rId2"/>
    <sheet name="Ringkasan &amp; Panduan" sheetId="3" r:id="rId3"/>
  </sheets>
  <calcPr calcId="191029" fullCalcOnLoad="1"/>
</workbook>
"""

    workbook_rels = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet2.xml"/>
  <Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet3.xml"/>
  <Relationship Id="rId4" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>
</Relationships>
"""

    out_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", content_types)
        zf.writestr("_rels/.rels", root_rels)
        zf.writestr("xl/workbook.xml", workbook_xml)
        zf.writestr("xl/_rels/workbook.xml.rels", workbook_rels)
        zf.writestr("xl/styles.xml", build_styles_xml())
        zf.writestr("xl/worksheets/sheet1.xml", build_places_sheet_xml(places))
        zf.writestr("xl/worksheets/sheet2.xml", build_branches_sheet_xml(places))
        zf.writestr("xl/worksheets/sheet3.xml", build_guide_sheet_xml(places))


def main() -> None:
    places = load_places()
    assert len(places) >= 74, f"Harap cek src/content/places, hanya ditemukan {len(places)} tempat."
    build_workbook_package(places, OUTPUT_XLSX)
    print(f"OK: {OUTPUT_XLSX} berhasil dibuat ({len(places)} tempat + slot siap isi hingga baris {MAX_PLACE_ROW}).")


if __name__ == "__main__":
    main()
