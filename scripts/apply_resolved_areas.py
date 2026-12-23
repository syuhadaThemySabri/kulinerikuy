"""Terapkan hasil pemetaan area populer dan wilayah (cityOrRegency) yang ditelusuri
langsung dari 68 tautan Google Maps terverifikasi pemilik ke src/content/places/*.md.

Jalankan dari root repo:
  python scripts/apply_resolved_areas.py
"""
from __future__ import annotations

from pathlib import Path
from sync_from_excel import dump_place_markdown, parse_markdown_file

ROOT = Path(__file__).resolve().parent.parent
PLACES_DIR = ROOT / "src" / "content" / "places"

# Pemetaan 68 tempat published berdasarkan koordinat redirect Google Maps + reverse geocode OSM.
VERIFIED_AREAS: dict[str, tuple[list[str], str]] = {
    # Antapani (1)
    "ojiisan-ramen": (["Antapani"], "Kota Bandung"),
    # Astana Anyar & Cibadak (4)
    "bakmi-aseu": (["Astana Anyar & Cibadak"], "Kota Bandung"),
    "batagor-sanjaya-rasa": (["Astana Anyar & Cibadak"], "Kota Bandung"),
    "nasi-goreng-bistik-aa": (["Astana Anyar & Cibadak"], "Kota Bandung"),
    "soto-bandung-pak-simon": (["Astana Anyar & Cibadak"], "Kota Bandung"),
    # Braga & Alun-Alun (4)
    "blue-doors": (["Braga & Alun-Alun"], "Kota Bandung"),
    "kopi-aroma": (["Braga & Alun-Alun"], "Kota Bandung"),
    "roti-sidodadi": (["Braga & Alun-Alun"], "Kota Bandung"),
    "warung-kopi-purnama": (["Braga & Alun-Alun"], "Kota Bandung"),
    # Buah Batu & Turangga (3)
    "fugol-coffee-roasters": (["Buah Batu & Turangga"], "Kota Bandung"),
    "mie-ayam-imami": (["Buah Batu & Turangga"], "Kota Bandung"),
    "soto-ahri": (["Buah Batu & Turangga"], "Kota Bandung"),
    # Ciateul & Sawah Kurung (2)
    "batagor-pak-ano": (["Ciateul & Sawah Kurung"], "Kota Bandung"),
    "mie-baso-urat-oboy": (["Ciateul & Sawah Kurung"], "Kota Bandung"),
    # Cihapit & Riau (13)
    "batagor-kahuripan": (["Cihapit & Riau"], "Kota Bandung"),
    "bolen-lilit-yogya": (["Cihapit & Riau"], "Kota Bandung"),
    "cuanki-ohang": (["Cihapit & Riau"], "Kota Bandung"),
    "cwie-mie-lombok": (["Cihapit & Riau"], "Kota Bandung"),
    "drunk-baker": (["Cihapit & Riau"], "Kota Bandung"),
    "kopi-saring-sinar-pagi": (["Cihapit & Riau"], "Kota Bandung"),
    "kopi-toko-djawa": (["Cihapit & Riau"], "Kota Bandung"),
    "lomie-ciliwung": (["Cihapit & Riau"], "Kota Bandung"),
    "sate-gandapura": (["Cihapit & Riau"], "Kota Bandung"),
    "sate-pak-gito": (["Cihapit & Riau"], "Kota Bandung"),
    "sop-konro-marannu": (["Cihapit & Riau"], "Kota Bandung"),
    "teapotto": (["Cihapit & Riau"], "Kota Bandung"),
    "terve-chocolate": (["Cihapit & Riau"], "Kota Bandung"),
    # Cihanjuang (1)
    "batagor-abrag-stone": (["Cihanjuang"], "Kabupaten Bandung Barat"),
    # Dago (7)
    "bolen-kartika-sari": (["Dago"], "Kota Bandung"),
    "kozi-coffee": (["Dago"], "Kota Bandung"),
    "toko-kopi-lajeng": (["Dago"], "Kota Bandung"),
    "tsukamie-noodle-bar": (["Dago"], "Kota Bandung"),
    "two-hands-full": (["Dago"], "Kota Bandung"),
    "warung-perkedel-ibu-kokom": (["Dago"], "Kabupaten Bandung"),
    "wheels-coffee-roastery": (["Dago"], "Kota Bandung"),
    # Dipatiukur & Sekeloa (10)
    "bakmie-ayam-58": (["Dipatiukur & Sekeloa"], "Kota Bandung"),
    "bebek-ali-borme": (["Dipatiukur & Sekeloa"], "Kota Bandung"),
    "bebeke-om-aris": (["Dipatiukur & Sekeloa"], "Kota Bandung"),
    "lomie-imam-bonjol": (["Dipatiukur & Sekeloa"], "Kota Bandung"),
    "madalangu-bakehouse": (["Dipatiukur & Sekeloa"], "Kota Bandung"),
    "makmur-jaya-coffee": (["Dipatiukur & Sekeloa"], "Kota Bandung"),
    "mie-ayam-bang-bob": (["Dipatiukur & Sekeloa"], "Kota Bandung"),
    "mie-ayam-mi-ku": (["Dipatiukur & Sekeloa"], "Kota Bandung"),
    "pempek-sekeloa": (["Dipatiukur & Sekeloa"], "Kota Bandung"),
    "sambal-mangga-cak-kohar": (["Dipatiukur & Sekeloa"], "Kota Bandung"),
    # Gegerkalong & Setiabudi (2)
    "kineruku": (["Gegerkalong & Setiabudi"], "Kota Bandung"),
    "waroeng-snoepen": (["Gegerkalong & Setiabudi"], "Kota Bandung"),
    # Kopo (1)
    "mie-ayam-tulus": (["Kopo"], "Kabupaten Bandung"),
    # Kosambi & Simpang Lima (4)
    "baso-kang-mus": (["Kosambi & Simpang Lima"], "Kota Bandung"),
    "mie-baso-bintang-avon": (["Kosambi & Simpang Lima"], "Kota Bandung"),
    "pabrik-kopi-dartoyo": (["Kosambi & Simpang Lima"], "Kota Bandung"),
    "roti-bumbu-bakar-cari-rasa": (["Kosambi & Simpang Lima"], "Kota Bandung"),
    # Lengkong & Burangrang (9)
    "batagor-h-isan": (["Lengkong & Burangrang"], "Kota Bandung"),
    "cizz-cheesecake": (["Lengkong & Burangrang"], "Kota Bandung"),
    "emperano-pizza": (["Lengkong & Burangrang"], "Kota Bandung"),
    "kinterra-space": (["Lengkong & Burangrang"], "Kota Bandung"),
    "mie-123": (["Lengkong & Burangrang"], "Kota Bandung"),
    "mie-baso-akung": (["Lengkong & Burangrang"], "Kota Bandung"),
    "mie-boing": (["Lengkong & Burangrang"], "Kota Bandung"),
    "sekoteng-bangkok": (["Lengkong & Burangrang"], "Kota Bandung"),
    "soto-karapitan": (["Lengkong & Burangrang"], "Kota Bandung"),
    # Pahlawan & Suci (3)
    "bakmi-pelita": (["Pahlawan & Suci"], "Kota Bandung"),
    "mie-ayam-pakde": (["Pahlawan & Suci"], "Kota Bandung"),
    "sate-padang-takana-juo": (["Pahlawan & Suci"], "Kota Bandung"),
    # Paskal & Pajajaran (3)
    "bakmi-pandu": (["Paskal & Pajajaran"], "Kota Bandung"),
    "bbq-mountain-boys-burger": (["Paskal & Pajajaran"], "Kota Bandung"),
    "dreezel-coffee": (["Paskal & Pajajaran"], "Kota Bandung"),
    # Sarijadi & Pasteur (1)
    "mie-soobek": (["Sarijadi & Pasteur"], "Kota Bandung"),
}


def main() -> None:
    assert len(VERIFIED_AREAS) == 68, f"Harusnya 68 tempat, ada {len(VERIFIED_AREAS)}"
    updated = 0
    for pid, (areas, city) in VERIFIED_AREAS.items():
        path = PLACES_DIR / f"{pid}.md"
        data, body = parse_markdown_file(path)
        data["area"] = areas
        data["cityOrRegency"] = city
        path.write_text(dump_place_markdown(data, body), encoding="utf-8")
        updated += 1

    unique_areas = sorted({a for areas, _ in VERIFIED_AREAS.values() for a in areas})
    print(f"OK: {updated} file places diperbarui dengan {len(unique_areas)} area populer & cityOrRegency.")


if __name__ == "__main__":
    main()
