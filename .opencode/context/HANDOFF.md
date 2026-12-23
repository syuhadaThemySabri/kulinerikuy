# HANDOFF

## 1. Project Context
Direktori kuliner personal Bandung Raya. Astro 5 + Content Layer + GitHub Pages (`base: '/kulinerikuy'`), statis, gratis, mobile-first, ramah lintas usia. Root `D:\Project\Kuliner`. Rencana di `docs/PROJECT_PLAN.md`, arah desain & suara tulisan di `docs/DESIGN.md`.

## 2. Current Status
Sprint 0 sampai Sprint 7 tuntas, dan tahap sinkronisasi pertama dari `data/kuliner_bandung_maps_crosscheck.xlsx` selesai: **68 dari 74 tempat resmi `published` (`locationStatus: verified`)** dengan tautan Google Maps valid dan 8 koreksi nama tempat. Enam tempat tanpa link Maps tetap aman di `needs_review`.

## 3. Verified Findings
- `npm run sync:excel` & `npm run verify:places` -> OK (74 file valid: 68 published, 6 needs_review, 68 URL Maps unik).
- `npm run build` (`astro check && astro build`) -> `0 errors, 0 warnings, 0 hints`; membangun **88 halaman HTML** (termasuk 68 halaman `/tempat/<slug>/`) + `/sitemap.xml`.
- `npm run audit:site` -> OK (88 halaman HTML valid, 2.519 tautan/aset internal utuh, 86 URL di `sitemap.xml`, 0 em dash, 0 broken link).

## 4. Work in Progress
Tidak ada. Langkah 1 sinkronisasi 68 tempat tuntas.

## 5. Pending Work
- HIGH (Langkah 2, arahan pemilik): telusuri tautan Google Maps dari 68 tempat yang sudah tayang untuk menentukan `area` populer dan `cityOrRegency` yang akurat (tidak asal salin `proposedArea`) agar filter Area di `/direktori/` bisa aktif.
- MEDIUM (bertahap oleh pemilik): lengkapi cabang tambahan (Sheet 2), Rating Pribadi & Dateng Lagi (`VerdictStrip`), serta keputusan untuk 6 tempat kosong (tutup permanen vs tidak ada pin Maps).
- MEDIUM (Sprint 8 sebelum peluncuran final): keputusan nama publik final (menggantikan sementara `Bandung Food Guide`).

## 6. Constraints dan Asumsi
- Jangan mengarang alamat, koordinat, jam buka, harga, rating, foto, ulasan, wilayah, atau tautan peta.
- Hanya listing `published` dengan `visited: true` dan minimal satu `mapsLinks` terverifikasi (`https://...`) yang boleh tampil di direktori publik (`D-008`, `D-009`).
- Gaya bahasa mengikuti bagian 6 `docs/DESIGN.md` (`D-019`, tanpa em dash).
- Push setiap perubahan ke GitHub (`origin/main`).

## 7. Next Action
Telusuri 68 tautan Google Maps yang sudah terisi untuk memverifikasi area populer (`area`) dan wilayah (`cityOrRegency`), lalu konfirmasikan ke pemilik sebelum mengaktifkan filter Area di `/direktori/`.
