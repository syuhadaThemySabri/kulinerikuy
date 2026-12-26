"""Sinkronisasi data dari data/kuliner_bandung_maps_crosscheck.xlsx ke src/content/places/*.md.

Aturan:
- Tidak mengarang data: hanya mengimpor nilai yang benar-benar diisi pemilik di Excel.
- Tempat dengan tautan Google Maps valid (https://) di Sheet 1 otomatis ditandai:
  mapsLinks: [{ url, verified: true }], locationStatus: "verified", contentStatus: "published"
  (kecuali jika wilayahnya Kabupaten Sumedang yang masih ditunda atau ditandai draft).
- Tempat tanpa tautan Google Maps tetap ditahan di locationStatus: "unverified" & contentStatus: "needs_review".
- Koreksi nama usaha dari Excel diterapkan ke field `name` tanpa mengubah `sourceTrace.rawLine`.
- Kolom `area` hanya diisi jika pemilik mengisi kolom "Area Populer (Final)" di Excel.

Jalankan dari root repo:
  python scripts/sync_from_excel.py
"""
from __future__ import annotations

import json
import re
import subprocess
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
XLSX_PATH = ROOT / "data" / "kuliner_bandung_maps_crosscheck.xlsx"
PLACES_DIR = ROOT / "src" / "content" / "places"

NS = {"s": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}


def slugify(text: str) -> str:
    s = text.lower().strip()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")


def col_to_idx(ref: str) -> int:
    letters = re.match(r"^([A-Z]+)", ref).group(1)
    idx = 0
    for ch in letters:
        idx = idx * 26 + (ord(ch) - 64)
    return idx - 1


def read_excel_sheets(xlsx_path: Path) -> tuple[list[dict], dict[str, list[dict]]]:
    with zipfile.ZipFile(xlsx_path) as zf:
        shared: list[str] = []
        if "xl/sharedStrings.xml" in zf.namelist():
            for si in ET.fromstring(zf.read("xl/sharedStrings.xml")).findall("s:si", NS):
                shared.append("".join(t.text or "" for t in si.findall(".//s:t", NS)))

        wb = ET.fromstring(zf.read("xl/workbook.xml"))
        rels = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
        rel_map = {r.attrib["Id"]: r.attrib["Target"] for r in rels}

        sheet_targets: dict[str, str] = {}
        for sh in wb.findall(".//s:sheet", NS):
            rid = sh.attrib["{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"]
            target = rel_map[rid].lstrip("/")
            if not target.startswith("xl/"):
                target = "xl/" + target
            sheet_targets[sh.attrib["name"]] = target

        def parse_sheet(name: str) -> list[list[str]]:
            root = ET.fromstring(zf.read(sheet_targets[name]))
            rows_out: list[list[str]] = []
            for row in root.findall(".//s:sheetData/s:row", NS):
                vals: dict[int, str] = {}
                for c in row.findall("s:c", NS):
                    ci = col_to_idx(c.attrib["r"])
                    t = c.attrib.get("t")
                    if t == "s":
                        v = c.find("s:v", NS)
                        val = shared[int(v.text)] if v is not None and v.text is not None else ""
                    elif t == "inlineStr":
                        val = "".join(el.text or "" for el in c.findall(".//s:t", NS))
                    else:
                        v = c.find("s:v", NS)
                        val = v.text if v is not None and v.text is not None else ""
                    vals[ci] = val.strip()
                if vals:
                    max_c = max(vals.keys())
                    rows_out.append([vals.get(i, "") for i in range(max_c + 1)])
            return rows_out

        s1_rows = parse_sheet("Daftar Tempat")
        s2_rows = parse_sheet("Cabang Tambahan")

    def cell(arr: list[str], idx: int) -> str:
        return arr[idx].strip() if idx < len(arr) else ""

    # Parse Sheet 2: additional branches keyed by place id
    extra_branches: dict[str, list[dict]] = {}
    for arr in s2_rows[1:]:
        pid = cell(arr, 0)
        label = cell(arr, 2)
        url = cell(arr, 3)
        verif = cell(arr, 5).lower()
        if pid and url.startswith("https://"):
            branch_obj: dict = {"url": url, "verified": verif != "tidak"}
            if label:
                branch_obj["label"] = label
            extra_branches.setdefault(pid, []).append(branch_obj)

    # Parse Sheet 1: main places
    places: list[dict] = []
    for arr in s1_rows[1:]:
        name = cell(arr, 2)
        if not name:
            continue
        places.append(
            {
                "id": cell(arr, 1),
                "name": name,
                "category": cell(arr, 3),
                "area": [a.strip() for a in cell(arr, 5).split(",") if a.strip()],
                "cityOrRegency": cell(arr, 6),
                "addressText": cell(arr, 8),
                "hasMultipleBranches": cell(arr, 9).lower() == "ya",
                "branchLabel": cell(arr, 10),
                "mapsUrl": cell(arr, 11),
                "visited": cell(arr, 13).lower() != "tidak",
                "locationStatus": cell(arr, 14),
                "contentStatus": cell(arr, 15),
                "tags": [t.strip() for t in cell(arr, 16).split(",") if t.strip()],
                "foodTypes": [f.strip() for f in cell(arr, 17).split(",") if f.strip()],
                "personalNote": cell(arr, 19),
            }
        )

    return places, extra_branches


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
    if re.fullmatch(r"-?\d+(?:\.\d+)?", raw):
        return float(raw) if "." in raw else int(raw)
    return raw


def parse_markdown_file(path: Path) -> tuple[dict, str]:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n?([\s\S]*)$", text, re.S)
    if not m:
        raise ValueError(f"Frontmatter tidak valid di {path}")
    lines = m.group(1).splitlines()
    body = m.group(2)

    data: dict = {}
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        km = re.match(r"^([A-Za-z0-9_]+):(.*)$", line)
        if not km:
            i += 1
            continue
        key, rest = km.group(1), km.group(2).strip()
        if rest != "":
            data[key] = parse_scalar(rest)
            i += 1
            continue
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
                om = re.match(r"^([A-Za-z0-9_]+):(.*)$", val_part)
                if om:
                    item_obj = {om.group(1): parse_scalar(om.group(2))}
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

    return data, body


def yaml_scalar(val) -> str:
    if isinstance(val, bool):
        return "true" if val else "false"
    if val is None:
        return "null"
    if isinstance(val, (int, float)):
        return str(val)
    return json.dumps(str(val), ensure_ascii=False)


def dump_place_markdown(data: dict, body: str) -> str:
    order = [
        "id",
        "name",
        "category",
        "classificationStatus",
        "foodTypes",
        "tags",
        "area",
        "proposedArea",
        "district",
        "cityOrRegency",
        "locationNoteRaw",
        "addressText",
        "hasMultipleBranches",
        "mapsLinks",
        "allowPublishWithoutMaps",
        "locationStatus",
        "visited",
        "personalNote",
        "personalRating",
        "wouldRevisit",
        "longReviewStatus",
        "storySlug",
        "photos",
        "featured",
        "contentStatus",
        "sourceTrace",
        "sourceNotes",
    ]

    lines = ["---"]
    for key in order:
        if key not in data or data[key] is None:
            continue
        val = data[key]
        if isinstance(val, list):
            if not val:
                lines.append(f"{key}: []")
            elif isinstance(val[0], dict):
                lines.append(f"{key}:")
                for item in val:
                    first = True
                    for k, v in item.items():
                        if v is None:
                            continue
                        prefix = "  - " if first else "    "
                        lines.append(f"{prefix}{k}: {yaml_scalar(v)}")
                        first = False
            else:
                lines.append(f"{key}:")
                for item in val:
                    lines.append(f"  - {yaml_scalar(item)}")
        elif isinstance(val, dict):
            lines.append(f"{key}:")
            for k, v in val.items():
                lines.append(f"  {k}: {yaml_scalar(v)}")
        else:
            lines.append(f"{key}: {yaml_scalar(val)}")
    lines.append("---")
    content = "\n".join(lines) + "\n"
    if body.strip():
        content += "\n" + body.strip() + "\n"
    return content


def main() -> None:
    excel_places, extra_branches = read_excel_sheets(XLSX_PATH)
    published_count = 0
    pending_count = 0
    renamed_count = 0
    created_count = 0

    for row in excel_places:
        pid = row["id"] or slugify(row["name"])
        if not pid:
            continue
        md_path = PLACES_DIR / f"{pid}.md"

        if not md_path.exists():
            # Hanya buat entri baru otomatis untuk tempat baru (id kosong di Excel)
            if row["id"]:
                continue
            category = row["category"] or "nasi-teman"
            data = {
                "id": pid,
                "name": row["name"],
                "category": category,
                "classificationStatus": "owner_confirmed",
                "foodTypes": row["foodTypes"],
                "tags": row["tags"],
                "area": row["area"],
                "proposedArea": [],
                "locationNoteRaw": row["addressText"] or "",
                "hasMultipleBranches": row["hasMultipleBranches"],
                "mapsLinks": [],
                "locationStatus": "unverified",
                "visited": row["visited"],
                "longReviewStatus": "none",
                "photos": [],
                "featured": False,
                "contentStatus": "needs_review",
                "sourceTrace": {
                    "sourceFile": "OWNER_ADDITION",
                    "sourceSection": "Tambahan pemilik di Excel",
                    "sourceIndex": 1,
                    "sourceLine": None,
                    "rawLine": "",
                },
                "sourceNotes": ["Ditambahkan pemilik melalui workbook Excel."],
            }
            body = ""
            created_count += 1
        else:
            data, body = parse_markdown_file(md_path)

        # Terapkan koreksi nama usaha dari pemilik
        if row["name"] and row["name"] != data.get("name"):
            old_name = data.get("name", "")
            data["name"] = row["name"]
            renamed_count += 1
            note = f'Koreksi nama oleh pemilik di Excel: "{old_name}" -> "{row["name"]}".'
            notes = list(data.get("sourceNotes") or [])
            if note not in notes:
                notes.append(note)
            data["sourceNotes"] = notes

        if row["category"]:
            data["category"] = row["category"]

        # Area final, wilayah, alamat, catatan pribadi hanya diisi jika benar-benar diisi pemilik
        if row["area"]:
            data["area"] = row["area"]
        if row["cityOrRegency"]:
            data["cityOrRegency"] = row["cityOrRegency"]
        if row["addressText"]:
            data["addressText"] = row["addressText"]
        if row["personalNote"]:
            data["personalNote"] = row["personalNote"]
        if row["foodTypes"]:
            data["foodTypes"] = row["foodTypes"]
        if row["tags"]:
            data["tags"] = row["tags"]

        data["hasMultipleBranches"] = row["hasMultipleBranches"]
        data["visited"] = row["visited"]

        # Susun mapsLinks dari Sheet 1 + Sheet 2
        maps_links: list[dict] = []
        if row["mapsUrl"].startswith("https://"):
            primary: dict = {"url": row["mapsUrl"], "verified": True}
            if row["branchLabel"]:
                primary["label"] = row["branchLabel"]
            maps_links.append(primary)

        for br in extra_branches.get(pid, []):
            if all(existing["url"] != br["url"] for existing in maps_links):
                maps_links.append(br)

        data["mapsLinks"] = maps_links

        has_verified_map = any(item.get("verified") for item in maps_links)
        is_sumedang = data.get("cityOrRegency") == "Kabupaten Sumedang"

        if has_verified_map and data["visited"] and not is_sumedang and row["contentStatus"] != "draft":
            data["locationStatus"] = "verified"
            data["contentStatus"] = "published"
            published_count += 1
        elif data.get("allowPublishWithoutMaps") and data.get("locationNoteRaw") and data["visited"]:
            data["locationStatus"] = "unverified"
            data["contentStatus"] = "published"
            published_count += 1
        else:
            data["locationStatus"] = "unverified"
            data["contentStatus"] = "needs_review"
            pending_count += 1

        md_path.write_text(dump_place_markdown(data, body), encoding="utf-8")

    subprocess.run(["node", str(ROOT / "scripts" / "sync_place_folders.mjs")], check=True)
    print(
        f"Sinkronisasi Excel selesai: {published_count} tempat -> published, "
        f"{pending_count} tempat -> needs_review, {created_count} tempat baru dibuat, "
        f"{renamed_count} nama dikoreksi."
    )


if __name__ == "__main__":
    main()
