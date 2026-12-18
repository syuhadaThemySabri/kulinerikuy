"""Bangun inventaris Sprint 0 dari data/source/KULINERIKUY.txt.

Usulan kategori di bawah adalah usulan, bukan keputusan final. Teks sumber
dibaca apa adanya; script ini tidak menambah alamat, wilayah, atau fakta lain.
Jalankan dari root repo: python scripts/sprint0_build_inventory.py
"""
import csv
import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "data" / "source" / "KULINERIKUY.txt"
ADDITIONS_SECTION = "Tambahan pemilik proyek (2026-12-18)"

# Tempat di luar KULINERIKUY.txt yang ditambahkan atas permintaan pemilik proyek.
# Lokasi belum diketahui dan sengaja dikosongkan.
ADDITIONS = [
    ("Bakmi Aseu", "Ejaan nama dari pesan pemilik, belum dikonfirmasi."),
    ("Mie Baso Pangsit Miskam", "Ditulis pemilik sebagai 'Mie baso pangsit miskam'. Ejaan resmi belum dikonfirmasi."),
]

# Area populer yang diusulkan dari nama jalan atau penanda di teks sumber.
# Hanya usulan untuk dikoreksi pemilik. Tidak ada pengetahuan lokasi dari luar sumber.
AREA = {
    "Mie Baso Bintang Avon": ["Simpang Lima"],
    "Mie Baso Akung": ["Lodaya"],
    "Mie 123": ["Emong"],
    "Mie Soobek": ["Sarimadu"],
    "Mie Ayam Bang Bob": ["Tubagus Ismail"],
    "Ojiisan Ramen": ["Gelap Nyawang"],
    "Mie Ayam Pakde": ["Pahlawan"],
    "Cwie Mie Lombok": ["Lombok"],
    "Bakmi Pelita": ["Hasan Mustopa"],
    "Cuanki Ohang": ["Saninten"],
    "Lomie Imam Bonjol": ["Imam Bonjol"],
    "Lomie Ciliwung": ["Ciliwung"],
    "Lomie Telkom": ["Gasibu"],
    "Tsukamie Noodle Bar": ["Dipatiukur"],
    "Bakmie Ayam 58": ["Dipatiukur"],
    "Baso Kang Mus": ["Naripan"],
    "Bakmi Pandu": ["Pandu"],
    "Mie Ayam Imami": ["Turangga"],
    "Mie Ayam Tulus": ["Kopo"],
    "Mie Boing": ["Lengkong"],
    "Mie Baso Urat Oboy": ["Sawahkurung"],
    "Mie Ayam Mi-ku": ["Kibagus Rangin"],
    "Baso Tahu Pak Ade": ["Saparua"],
    "Batagor H. Isan": ["Tubagus Ismail"],
    "Batagor Pak Ano": ["Ciateul"],
    "Batagor Kahuripan": ["Riau"],
    "Batagor Abrag Stone": ["Cihanjuang"],
    "Batagor Sanjaya Rasa": ["Cibadak"],
    "Sate Gandapura": ["Gandapura"],
    "Sate Pak Gito": ["Cihapit"],
    "Sate Padang Takana Juo": ["Sukaluyu"],
    "Soto Bandung Pak Simon": ["Cibadak"],
    "Soto Karapitan": ["Karapitan"],
    "Sop Konro Marannu": ["Riau"],
    "Soto Ahri": ["Buah Batu"],
    "Bebeke Om Aris": ["Dipatiukur"],
    "Bebek Ali Borme": ["Dipatiukur"],
    "Sambal Mangga Cak Kohar": ["Dipatiukur"],
    "D'Okeh": ["Sariwangi", "Cihanjuang"],
    "Warung Perkedel Ibu Kokom": ["Sekejolang"],
    "BBQ Mountain Boys Burger": ["Paskal"],
    "Emperano Pizza": ["Lengkong"],
    "Waroeng Snoepen": ["Pondok Hijau"],
    "Madalangu Bakehouse": ["Dipatiukur"],
    "Roti Sidodadi": ["Otista"],
    "Cizz Cheesecake": ["Laswi"],
    "Drunk Baker": ["Cihapit"],
    "Roti Bumbu Bakar Cari Rasa": ["Kosambi"],
    "Taiyaki/Bungeoppang": ["Lengkong"],
    "Makmur Jaya Coffee": ["Sawunggaling"],
    "Blue Doors": ["Alkateri"],
    "Kopi Toko Djawa": ["Braga"],
    "Fugol Coffee Roasters": ["Buah Batu"],
    "Two Hands Full": ["Dago"],
    "Dreezel Coffee": ["Arjuna"],
    "Teapotto": ["Bengawan"],
    "Kozi Coffee": ["Dago"],
    "Warung Kopi Purnama": ["Alkateri"],
    "Kopi Saring Sinar Pagi": ["Lombok"],
    "Kopi Aroma": ["Banceuy"],
    "Kineruku": ["Hegarmanah"],
    "Pabrik Kopi Dartoyo": ["Simpang Lima"],
    "Wheels Coffee Roastery": ["Riau"],
    "Kinterra Space": ["Talaga Bodas"],
    "Toko Kopi Lajeng": ["Dago"],
    "Nasi Goreng Bistik AA": ["Astana Anyar"],
    "Pempek Sekeloa": ["Sekeloa"],
    "Terve Chocolate": ["Bengawan"],
    "Reds Dipo Seafood": ["Dipatiukur"],
    "Sekoteng Bangkok": ["Gatot Subroto"],
}

# Catatan untuk usulan area yang memuat tafsiran.
AREA_NOTES = {
    "Tsukamie Noodle Bar": "Sumber: 'dari DU agak masuk'. DU ditafsirkan Dipatiukur, mohon koreksi.",
    "Bebek Ali Borme": "Sumber: 'Jl. Teuku Umar, deket DU'. DU ditafsirkan Dipatiukur, mohon koreksi.",
    "Madalangu Bakehouse": "Sumber: 'Jl. Pager Gunung, deket DU'. DU ditafsirkan Dipatiukur, mohon koreksi.",
    "Kozi Coffee": "Sumber: Jl. Bukit Dago Selatan. Digabung ke Dago, mohon koreksi.",
    "Toko Kopi Lajeng": "Sumber: Jl. Bukit Dago Selatan. Digabung ke Dago, mohon koreksi.",
    "Pempek Sekeloa": "Sumber: 'deket DU'. Area dipakai dari nama jalan: Sekeloa.",
    "Roti Bumbu Bakar Cari Rasa": "Sumber: Jl. A. Yani, deket pasar kosambi. Memakai penanda Kosambi.",
}

CATEGORIES = {
    "mie-miean": "Mie-Miean",
    "bakso-baso-tahu": "Bakso, Baso Tahu & Kawan-Kawan",
    "sate-satean": "Sate-Satean",
    "soto-sop": "Soto, Sop, dan Kolega",
    "nasi-teman": "Nasi dan Temen-temennya",
    "jajanan-cemilan": "Jajanan & Camilan",
    "western-mancanegara": "Western & Mancanegara",
    "roti-kue-pastry": "Roti, Kue, dan Pastry",
    "kopi-teh": "Kopi dan Teh",
}

# Kategori asal di sumber -> kategori usulan bawaan untuk entri tanpa catatan khusus.
SECTION_DEFAULT = {
    "Soal Mie dan Baso": "mie-miean",
    "Baso tahu dan Batagor": "bakso-baso-tahu",
    "Sate-Satean": "sate-satean",
    "Soto dan Sop": "soto-sop",
    "Ayam, Bebek, Pecel, dan kawan-kawan": "nasi-teman",
    "Western": "western-mancanegara",
    "Bakery, Pastry, and Dessert": "roti-kue-pastry",
    "Kopi dan Teh": "kopi-teh",
    "Honorable Mention (nyampur-nyampur)": None,
    ADDITIONS_SECTION: "mie-miean",
}

# nama -> (kategori usulan, keyakinan, pertanyaan klasifikasi atau None)
OVERRIDES = {
    "Mie Baso Bintang Avon": ("mie-miean", "medium", "Nama memuat mie dan baso. Mana yang jadi identitas utama?"),
    "Mie Baso Akung": ("mie-miean", "medium", "Nama memuat mie dan baso. Mana yang jadi identitas utama?"),
    "Mie Baso Urat Oboy": ("mie-miean", "medium", "Nama memuat mie dan baso. Mana yang jadi identitas utama?"),
    "Cuanki Ohang": ("mie-miean", "low", "Disebut di rencana sebagai ambigu: Mie-Miean atau Bakso, Baso Tahu & Kawan-Kawan?"),
    "Baso Kang Mus": ("bakso-baso-tahu", "medium", "Berada di bagian Mie dan Baso di sumber. Pindah ke Bakso, Baso Tahu & Kawan-Kawan disetujui?"),
    "Sambal Mangga Cak Kohar": ("nasi-teman", "low", "Rencana meminta konteks tempat dan menu yang dicoba. Menu belum diketahui."),
    "D'Okeh": ("nasi-teman", "medium", "Sumber menyebut 'semacam fried chicken like KFC'. Nasi dan Temen-temennya atau Western & Mancanegara?"),
    "Warung Perkedel Ibu Kokom": ("nasi-teman", "low", "Rencana: Nasi dan Temen-temennya atau Jajanan & Camilan, tergantung konteks makan."),
    "Roti Bumbu Bakar Cari Rasa": ("roti-kue-pastry", "medium", "Dari nama tampak seperti roti bakar. Tetap di Roti, Kue, dan Pastry?"),
    "Taiyaki/Bungeoppang": ("roti-kue-pastry", "low", "Roti, Kue, dan Pastry atau Jajanan & Camilan? Penulisan nama dengan garis miring juga perlu dipastikan."),
    "Kineruku": ("kopi-teh", "medium", "Berada di bagian Kopi dan Teh di sumber. Fokusnya memang kopi?"),
    "Nasi Goreng Bistik AA": ("nasi-teman", "high", None),
    "Pempek Sekeloa": ("jajanan-cemilan", "high", None),
    "Terve Chocolate": (None, "none", "Rencana: Roti, Kue, dan Pastry atau Jajanan & Camilan. Butuh keputusan pemilik."),
    "Reds Dipo Seafood": (None, "none", "Tidak ada kategori seafood. Butuh konteks dari pemilik proyek."),
    "Sekoteng Bangkok": ("jajanan-cemilan", "medium", "Sekoteng cenderung Jajanan & Camilan, kecuali minuman tradisional ingin dikelompokkan lain."),
}

# Keputusan pemilik proyek, 2026-12-18. nama -> kategori final.
OWNER_CATEGORY = {
    "Cuanki Ohang": "mie-miean",
    "Terve Chocolate": "jajanan-cemilan",
    "Reds Dipo Seafood": "nasi-teman",
    "Sambal Mangga Cak Kohar": "nasi-teman",
    "Warung Perkedel Ibu Kokom": "nasi-teman",
    "Taiyaki/Bungeoppang": "jajanan-cemilan",
    "D'Okeh": "nasi-teman",
    "Mie Baso Bintang Avon": "mie-miean",
    "Mie Baso Akung": "mie-miean",
    "Mie Baso Urat Oboy": "mie-miean",
    "Baso Kang Mus": "mie-miean",
    "Roti Bumbu Bakar Cari Rasa": "roti-kue-pastry",
    "Kineruku": "kopi-teh",
    "Sekoteng Bangkok": "jajanan-cemilan",
}

# Menu yang disebut pemilik proyek. nama -> foodTypes
OWNER_FOOD_TYPES = {"Sambal Mangga Cak Kohar": ["pecel ayam sambal mangga"]}

# Entri yang menurut pemilik proyek punya ulasan panjang (teks belum diterima).
LONG_REVIEW_PENDING = {
    "Mie 123",
    "Bakmi Aseu",
    "Tsukamie Noodle Bar",
    "Mie Baso Pangsit Miskam",
    "Mie Baso Bintang Avon",
}

# nama -> catatan flag dari teks sumber (tidak ada tambahan fakta)
FLAGS = {
    "Lomie Telkom": ["nama belum pasti (sumber: 'gatau nama benernya apa')"],
    "Batagor H. Isan": ["banyak cabang (sumber: 'cek aja')"],
    "Batagor Kahuripan": ["beberapa cabang (sumber: 'cek aja di google')"],
    "D'Okeh": ["dua cabang disebut: Jl. Sariwangi dan Jl. Cihanjuang"],
    "Kopi Toko Djawa": ["sumber: cuma ada cabangnya di tempat lain"],
    "Kozi Coffee": ["sumber: ada beberapa cabang lain"],
    "Bolen Lilit Yogya": ["tidak ada catatan lokasi di sumber", "banyak cabang (konfirmasi pemilik), beberapa cabang akan dicantumkan lewat Google Maps"],
    "Bolen Kartika Sari": ["tidak ada catatan lokasi di sumber", "banyak cabang (konfirmasi pemilik), beberapa cabang akan dicantumkan lewat Google Maps"],
    "Mie Ayam Tulus": ["lokasi hanya 'Kopo Permai', tanpa nama jalan"],
    "Waroeng Snoepen": ["lokasi hanya nama kompleks"],
    "Batagor Sanjaya Rasa": ["lokasi berupa persimpangan, bukan satu nama jalan"],
    "Lomie Imam Bonjol": ["berada di pujasera"],
    "Kopi Saring Sinar Pagi": ["sumber: buka pagi sampai agak siang, belum diverifikasi"],
    "Pabrik Kopi Dartoyo": ["bersebelahan dengan Mie Baso Bintang Avon menurut sumber"],
    "Warung Perkedel Ibu Kokom": ["lokasi dekat Tahura dan Tebing Keraton menurut sumber, wilayah administratif perlu dicek"],
}

# Lokasi yang wilayah administratifnya belum bisa ditentukan dari sumber saja.
REGION_CHECK = {
    "Batagor Abrag Stone": "Jl. Cihanjuang: cek kota/kabupaten",
    "D'Okeh": "Jl. Sariwangi dan Jl. Cihanjuang: cek kota/kabupaten",
    "Mie Ayam Tulus": "Kopo Permai: cek kota/kabupaten",
    "Warung Perkedel Ibu Kokom": "Jl. Sekejolang, dekat Tahura dan Tebing Keraton: cek kota/kabupaten",
    "BBQ Mountain Boys Burger": "Paskal Hypersquare: cek kota/kabupaten bila perlu",
    "Soto Ahri": "Kayuagung II, Buah Batu: cek kota/kabupaten",
    "Fugol Coffee Roasters": "Jl. Pasir Salam, Buah Batu: cek kota/kabupaten",
}

LONG_REVIEW_NOTE = (
    "Pemilik proyek menyebut lima tempat berulasan panjang: Mie 123, Bakmi Aseu, "
    "Tsukamie Noodle Bar, Mie Baso Pangsit Miskam, dan Mie Baso Bintang Avon. "
    "Kelimanya sudah tercatat di inventaris dengan status text_pending "
    "(dua tempat ditambahkan di luar KULINERIKUY.txt atas persetujuan pemilik). "
    "Teks ulasan belum diterima."
)


def slugify(text):
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    text = text.lower().replace("&", " dan ")
    text = re.sub(r"[^a-z0-9]+", "-", text).strip("-")
    return text


def parse():
    raw = SOURCE.read_bytes().decode("utf-8")
    lines = raw.splitlines()
    section = None
    entries = []
    for line_no, line in enumerate(lines, start=1):
        text = line.strip()
        if not text or text == "KULINERIKUY":
            continue
        m = re.match(r"^(\d+)\.\s+(.*)$", text)
        if not m:
            section = text
            continue
        idx = int(m.group(1))
        body = m.group(2).strip()
        pm = re.match(r"^(.*?)\s*\((.*)\)\s*$", body)
        if pm:
            name, note = pm.group(1).strip(), pm.group(2).strip()
        else:
            name, note = body, ""
        entries.append(
            {
                "sourceLine": line_no,
                "sourceSection": section,
                "sourceIndex": idx,
                "nameOriginal": name,
                "locationNoteRaw": note,
                "rawLine": text,
                "additionNote": "",
            }
        )
    for add_idx, (add_name, add_note) in enumerate(ADDITIONS, start=1):
        entries.append(
            {
                "sourceLine": None,
                "sourceSection": ADDITIONS_SECTION,
                "sourceIndex": add_idx,
                "nameOriginal": add_name,
                "locationNoteRaw": "",
                "rawLine": "",
                "additionNote": add_note,
            }
        )
    return entries


def build(entries):
    seen = set()
    rows = []
    for e in entries:
        name = e["nameOriginal"]
        section = e["sourceSection"]
        default_cat = SECTION_DEFAULT[section]
        if name in OVERRIDES:
            cat, conf, question = OVERRIDES[name]
        else:
            cat, conf, question = default_cat, "high", None
        slug = slugify(name)
        base, n = slug, 2
        while slug in seen:
            slug = f"{base}-{n}"
            n += 1
        seen.add(slug)
        flags = list(FLAGS.get(name, []))
        if e.get("additionNote"):
            flags.append(e["additionNote"])
            flags.append("tambahan di luar KULINERIKUY.txt; lokasi belum dicatat")
        if name == "Taiyaki/Bungeoppang":
            flags.append("tidak punya nama dagang, listing memakai nama produk; berjualan di Jl. Lengkong Kecil (konfirmasi pemilik)")
        if name in OWNER_CATEGORY:
            cat = OWNER_CATEGORY[name]
            conf = "confirmed"
            question = None
        if not e["locationNoteRaw"] and not e.get("additionNote"):
            if "tidak ada catatan lokasi di sumber" not in " ".join(flags):
                flags.append("tidak ada catatan lokasi di sumber")
        region_check = REGION_CHECK.get(name, "")
        if name in OWNER_CATEGORY:
            status = "owner_confirmed"
        else:
            status = "needs_decision" if cat is None else "proposed"
        rows.append(
            {
                "id": slug,
                "nameOriginal": name,
                "sourceSection": section,
                "sourceIndex": e["sourceIndex"],
                "sourceLine": e["sourceLine"],
                "locationNoteRaw": e["locationNoteRaw"],
                "rawLine": e["rawLine"],
                "proposedCategory": cat,
                "proposedCategoryName": CATEGORIES.get(cat, "BUTUH KEPUTUSAN"),
                "classificationStatus": status,
                "classificationConfidence": conf,
                "classificationQuestion": question or "",
                "proposedArea": AREA.get(name, []),
                "areaNote": AREA_NOTES.get(name, ""),
                "mapsUrl": "",
                "flags": flags,
                "regionCheck": region_check,
                "foodTypes": OWNER_FOOD_TYPES.get(name, []),
                "longReview": "text_pending" if name in LONG_REVIEW_PENDING else "none",
                "visited": True,
                "locationStatus": "unverified",
                "contentStatus": "needs_review",
            }
        )
    return rows


def write_outputs(rows):
    data_dir = ROOT / "data"
    source_count = sum(1 for r in rows if r["sourceLine"] is not None)
    addition_count = sum(1 for r in rows if r["sourceLine"] is None)
    (data_dir / "inventory.json").write_text(
        json.dumps(
            {
                "generatedFrom": "data/source/KULINERIKUY.txt",
                "sourceEntryCount": source_count,
                "ownerAdditionCount": addition_count,
                "entryCount": len(rows),
                "categories": CATEGORIES,
                "longReviewNote": LONG_REVIEW_NOTE,
                "entries": rows,
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    cols = [
        "id", "nameOriginal", "sourceSection", "sourceIndex", "sourceLine",
        "locationNoteRaw", "proposedCategory", "classificationStatus",
        "classificationConfidence", "classificationQuestion", "proposedArea",
        "areaNote", "mapsUrl", "flags", "regionCheck", "foodTypes",
        "longReview", "visited", "locationStatus", "contentStatus",
    ]
    with (data_dir / "inventory.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in rows:
            row = {c: r[c] for c in cols}
            row["proposedArea"] = " | ".join(r["proposedArea"])
            row["flags"] = " | ".join(r["flags"])
            row["foodTypes"] = " | ".join(r["foodTypes"])
            w.writerow(row)


if __name__ == "__main__":
    parsed = parse()
    inventory = build(parsed)
    write_outputs(inventory)
    print(f"entries: {len(inventory)}")
