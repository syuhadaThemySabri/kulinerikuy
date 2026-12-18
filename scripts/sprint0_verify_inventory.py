"""Periksa inventaris terhadap sumber: jumlah, nama, slug, dan kategori valid."""
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
src = (ROOT / "data" / "source" / "KULINERIKUY.txt").read_text(encoding="utf-8").splitlines()
inv = json.loads((ROOT / "data" / "inventory.json").read_text(encoding="utf-8"))
rows = inv["entries"]

numbered = [l.strip() for l in src if re.match(r"^\s*\d+\.\s", l)]
source_rows = [r for r in rows if r["sourceLine"] is not None]
addition_rows = [r for r in rows if r["sourceLine"] is None]

assert len(numbered) == 72, len(numbered)
assert len(source_rows) == 72, len(source_rows)
assert len(addition_rows) == 2, len(addition_rows)
assert len(rows) == 74, len(rows)
assert [r["rawLine"] for r in source_rows] == numbered, "rawLine tidak cocok dengan sumber"

slugs = [r["id"] for r in rows]
assert len(set(slugs)) == 74, "slug duplikat"

valid = set(inv["categories"])
for r in rows:
    assert r["proposedCategory"] in valid, r["id"]
    if r["sourceLine"] is not None:
        assert r["nameOriginal"] and r["nameOriginal"] in r["rawLine"], r["id"]
    assert r["visited"] is True and r["locationStatus"] == "unverified", r["id"]
    assert r["mapsUrl"] == "", f"mapsUrl tidak boleh diisi tebakan: {r['id']}"

pending_reviews = [r["nameOriginal"] for r in rows if r["longReview"] == "text_pending"]
assert len(pending_reviews) == 5, pending_reviews

print("sumber:", len(source_rows), "| tambahan pemilik:", len(addition_rows), "| total:", len(rows))
print("usulan kategori:", dict(Counter(r["proposedCategory"] for r in rows)))
print("status klasifikasi:", dict(Counter(r["classificationStatus"] for r in rows)))
print("ulasan panjang pending:", pending_reviews)
print("tanpa area usulan:", [r["nameOriginal"] for r in rows if not r["proposedArea"]])
print("OK")
