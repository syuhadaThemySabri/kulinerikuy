# HANDOFF

## 1. Project Context
Direktori kuliner personal Bandung Raya. Astro 5 + Content Layer + GitHub Pages (`base: '/kulinerikuy'`), statis, gratis, mobile-first, ramah lintas usia. Root `D:\Project\Kuliner`. Rencana di `docs/PROJECT_PLAN.md`, arah desain & suara tulisan di `docs/DESIGN.md`.

## 2. Current Status
Sprint 0 sampai Sprint 7 tuntas. Seluruh **68 tempat `published`** kini menggunakan titik Google Maps sebagai acuan tunggal lokasi publik (`D-023`: `addressText`, `area` dalam 16 area populer, `cityOrRegency`, dan tombol Google Maps untuk cabang yang didatangi langsung; catatan `.txt` lama yang usang tidak ditampilkan ke publik). Enam tempat tanpa link Maps tetap aman di `needs_review`.

## 3. Verified Findings
- `python scripts/apply_resolved_areas.py` & `npm run verify:places` -> OK (74 file valid: 68 published dengan `area` + `cityOrRegency` + 68 URL Maps unik, 6 needs_review).
- `npm run build` (`astro check && astro build`) -> `0 errors, 0 warnings, 0 hints`; membangun 88 halaman HTML + `/sitemap.xml`.
- `npm run audit:site` -> OK (88 halaman HTML valid, 0 em dash, 0 broken link).

## 4. Work in Progress
Tidak ada. Langkah 2 penelusuran area tuntas.

## 5. Pending Work
- MEDIUM (bertahap oleh pemilik): lengkapi cabang tambahan (Sheet 2), Rating Pribadi & Dateng Lagi (`VerdictStrip`), serta keputusan untuk 6 tempat kosong (tutup permanen vs tidak ada pin Maps).
- MEDIUM (Sprint 8 sebelum peluncuran final): keputusan nama publik final (menggantikan sementara `Bandung Food Guide`).

## 6. Constraints dan Asumsi
- Jangan mengarang alamat, koordinat, jam buka, harga, rating, foto, ulasan, wilayah, atau tautan peta.
- Hanya listing `published` dengan `visited: true` dan minimal satu `mapsLinks` terverifikasi (`https://...`) yang boleh tampil di direktori publik (`D-008`, `D-009`).
- Gaya bahasa mengikuti bagian 6 `docs/DESIGN.md` (`D-019`, tanpa em dash).
- Push setiap perubahan ke GitHub (`origin/main`).

## 7. Next Action
Tunggu tinjauan pemilik atas 16 area populer yang baru diaktifkan di `/direktori/` serta langkah lanjutan Sprint 8 (nama publik final, rating/repeat order, cabang tambahan, atau status 6 tempat tersisa).
