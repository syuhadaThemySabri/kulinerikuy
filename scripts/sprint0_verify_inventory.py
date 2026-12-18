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
assert len(numbered) == 72, len(numbered)
assert len(rows) == 72, len(rows)
assert [r["rawLine"] for r in rows] == numbered, "rawLine tidak cocok dengan sumber"
slugs = [r["id"] for r in rows]
assert len(set(slugs)) == 72, "slug duplikat"
valid = set(inv["categories"])
for r in rows:
    assert r["proposedCategory"] is None or r["proposedCategory"] in valid, r["id"]
    assert r["nameOriginal"] and r["nameOriginal"] in r["rawLine"], r["id"]
    assert r["visited"] == "unconfirmed" and r["locationStatus"] == "unverified"

print("sumber per bagian:", dict(Counter(r["sourceSection"] for r in rows)))
print("usulan kategori:", dict(Counter(r["proposedCategory"] or "BUTUH KEPUTUSAN" for r in rows)))
print("keyakinan:", dict(Counter(r["classificationConfidence"] for r in rows)))
print("tanpa catatan lokasi:", [r["nameOriginal"] for r in rows if not r["locationNoteRaw"]])
print("OK")
