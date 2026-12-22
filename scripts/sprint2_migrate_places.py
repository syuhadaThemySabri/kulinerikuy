"""Migrasi Sprint 2: ubah data/inventory.json + catatan lokasi Review panjang.txt
menjadi 74 file Markdown terstruktur di src/content/places/<id>.md.

Tidak ada alamat, koordinat, jam buka, harga, rating, atau URL peta yang dikarang.
Jalankan dari root repo: python scripts/sprint2_migrate_places.py
"""
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INVENTORY_PATH = ROOT / "data" / "inventory.json"
RAW_REVIEW_ROOT = ROOT / "Review panjang.txt"
RAW_REVIEW_ARCHIVE = ROOT / "data" / "source" / "REVIEW_PANJANG.txt"
PLACES_DIR = ROOT / "src" / "content" / "places"

MULTI_BRANCH_IDS = {
    "batagor-h-isan",
    "batagor-kahuripan",
    "d-okeh",
    "kopi-toko-djawa",
    "kozi-coffee",
    "bolen-lilit-yogya",
    "bolen-kartika-sari",
}

EXPLICIT_TAGS = {
    "bakmi-pelita": ["masuk-gang"],
    "lomie-imam-bonjol": ["pujasera"],
    "soto-karapitan": ["tendaan"],
    "kopi-saring-sinar-pagi": ["sarapan-pagi"],
    "bakmi-aseu": ["masuk-gang", "tendaan"],
}

# Fakta lokasi tambahan yang ditulis langsung pemilik proyek di Review panjang.txt (2026-12-22).
REVIEW_SOURCE_OVERRIDES = {
    "mie-123": {
        "extraNotes": ["Catatan lokasi di Review panjang.txt baris 1: Jalan Emong, Lengkong."],
    },
    "bakmi-aseu": {
        "locationNoteRaw": "Gg. Siti, Karanganyar, Astanaanyar",
        "proposedArea": ["Astana Anyar"],
        "extraNotes": [
            "Lokasi dari Review panjang.txt baris 4-5: Gg. Siti, Karanganyar, Astanaanyar (jualan tendaan di dalam gang).",
            "Area usulan 'Astana Anyar' ditarik dari teks sumber pemilik, menunggu konfirmasi.",
        ],
    },
    "tsukamie-noodle-bar": {
        "extraNotes": [
            "Review panjang.txt baris 7 menulis lokasi sebagai Jalan H. Wasid, Dipatiukur.",
        ],
    },
    "mie-baso-pangsit-miskam": {
        "locationNoteRaw": "Jalan Talaga Bodas, Burangrang",
        "proposedArea": ["Talaga Bodas"],
        "extraNotes": [
            "Lokasi dari Review panjang.txt baris 10-11: Jalan Talaga Bodas, Burangrang (pas di seberang kantor kecamatan Lengkong).",
            "Area usulan 'Talaga Bodas' ditarik dari nama jalan di sumber pemilik, menunggu konfirmasi.",
        ],
    },
    "mie-baso-bintang-avon": {
        "extraNotes": [
            "Catatan lokasi tambahan di Review panjang.txt baris 13-14: Jalan Ahmad Yani, kanan jalan dari arah Kosambi setelah persimpangan Jalan Veteran dan tepat sebelum Simpang Lima.",
        ],
    },
}


def yaml_str(val: str) -> str:
    return json.dumps(val, ensure_ascii=False)


def format_yaml_list(items: list[str], indent: int = 0) -> str:
    prefix = " " * indent
    if not items:
        return "[]"
    lines = [f"\n{prefix}  - {yaml_str(item)}" for item in items]
    return "".join(lines)


def archive_review_source() -> None:
    if not RAW_REVIEW_ROOT.exists():
        raise FileNotFoundError(f"File sumber tidak ditemukan: {RAW_REVIEW_ROOT}")
    RAW_REVIEW_ARCHIVE.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(RAW_REVIEW_ROOT, RAW_REVIEW_ARCHIVE)
    h_root = hashlib.sha256(RAW_REVIEW_ROOT.read_bytes()).hexdigest()
    h_arch = hashlib.sha256(RAW_REVIEW_ARCHIVE.read_bytes()).hexdigest()
    assert h_root == h_arch, "Hash salinan REVIEW_PANJANG.txt tidak cocok dengan sumber!"


def migrate() -> None:
    archive_review_source()
    inventory = json.loads(INVENTORY_PATH.read_text(encoding="utf-8"))
    entries = inventory["entries"]
    assert len(entries) == 74, f"Jumlah inventaris harus 74, ditemukan {len(entries)}"

    PLACES_DIR.mkdir(parents=True, exist_ok=True)
    for existing in PLACES_DIR.glob("*.md"):
        existing.unlink()

    gitkeep = PLACES_DIR / ".gitkeep"
    if gitkeep.exists():
        gitkeep.unlink()

    written = 0
    for entry in entries:
        slug = entry["id"]
        override = REVIEW_SOURCE_OVERRIDES.get(slug, {})

        location_note_raw = override.get("locationNoteRaw", entry["locationNoteRaw"])
        proposed_area = override.get("proposedArea", entry["proposedArea"])
        has_multi = slug in MULTI_BRANCH_IDS
        has_long_review = entry["longReview"] == "text_pending"

        entry_tags: list[str] = []
        if has_multi:
            entry_tags.append("multi-cabang")
        for t in EXPLICIT_TAGS.get(slug, []):
            if t not in entry_tags:
                entry_tags.append(t)
        if has_long_review and "ada-cerita" not in entry_tags:
            entry_tags.append("ada-cerita")

        source_notes: list[str] = []
        for flag in entry.get("flags", []):
            if slug in ("bakmi-aseu", "mie-baso-pangsit-miskam") and "lokasi belum dicatat" in flag:
                source_notes.append("Tambahan di luar KULINERIKUY.txt atas permintaan pemilik (2026-12-18).")
            else:
                source_notes.append(flag)
        if entry.get("areaNote"):
            source_notes.append(entry["areaNote"])
        if entry.get("regionCheck"):
            source_notes.append(f"Verifikasi wilayah: {entry['regionCheck']}")
        for extra in override.get("extraNotes", []):
            source_notes.append(extra)

        source_file = "KULINERIKUY.txt" if entry["sourceLine"] is not None else "OWNER_ADDITION"
        source_line_yaml = "null" if entry["sourceLine"] is None else str(entry["sourceLine"])
        long_review_status = "available_unformatted" if has_long_review else "none"

        lines = [
            "---",
            f"id: {yaml_str(slug)}",
            f"name: {yaml_str(entry['nameOriginal'])}",
            f"category: {yaml_str(entry['proposedCategory'])}",
            f"classificationStatus: {yaml_str(entry['classificationStatus'])}",
            f"foodTypes: {format_yaml_list(entry.get('foodTypes', []))}",
            f"tags: {format_yaml_list(entry_tags)}",
            "area: []",
            f"proposedArea: {format_yaml_list(proposed_area)}",
            f"locationNoteRaw: {yaml_str(location_note_raw)}",
            f"hasMultipleBranches: {'true' if has_multi else 'false'}",
            "mapsLinks: []",
            f"locationStatus: {yaml_str(entry['locationStatus'])}",
            f"visited: {'true' if entry['visited'] else 'false'}",
            f"longReviewStatus: {yaml_str(long_review_status)}",
            "photos: []",
            "featured: false",
            f"contentStatus: {yaml_str(entry['contentStatus'])}",
            "sourceTrace:",
            f"  sourceFile: {yaml_str(source_file)}",
            f"  sourceSection: {yaml_str(entry['sourceSection'])}",
            f"  sourceIndex: {entry['sourceIndex']}",
            f"  sourceLine: {source_line_yaml}",
            f"  rawLine: {yaml_str(entry['rawLine'])}",
            f"sourceNotes: {format_yaml_list(source_notes)}",
            "---",
            "",
        ]

        out_file = PLACES_DIR / f"{slug}.md"
        out_file.write_text("\n".join(lines), encoding="utf-8")
        written += 1

    print(f"Migrasi selesai: {written} file ditulis ke {PLACES_DIR.relative_to(ROOT)}")


if __name__ == "__main__":
    migrate()
