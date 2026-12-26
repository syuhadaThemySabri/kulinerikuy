# HANDOFF

## 1. Project Context
Direktori kuliner personal Bandung Raya (**Jajanin Bandung**). Astro 5 + Content Layer + GitHub Pages (`base: '/jajaninbandung'`), statis, gratis, mobile-first, ramah lintas usia. Root `D:\Project\Kuliner`. Rencana di `docs/PROJECT_PLAN.md`, arah desain & suara tulisan di `docs/DESIGN.md`.

## 2. Current Status
**Jajanin Bandung** (`D-025`) dengan palet **Hero Teal + Pastel** (`D-026`, Mode Siang & Mode Malam terverifikasi WCAG AA/AAA) sudah tuntas sampai Sprint 8. Seluruh **71 tempat aktif 100% `published`** (68 dengan titik Google Maps terverifikasi + 3 dengan patokan catatan awal), tersebar di 17 area populer dan 9 kategori, lengkap dengan 5 artikel cerita panjang.

## 3. Verified Findings
- `npm run verify:places` -> OK (71 file valid: 71 published, 0 needs_review, 68 URL Maps unik).
- `npm run build` (`astro check && astro build`) -> `0 errors, 0 warnings, 0 hints`; membangun **91 halaman HTML** + `/sitemap.xml`.
- `npm run audit:site` -> OK (91 halaman HTML valid, 89 URL di `sitemap.xml`, 0 em dash, 0 broken link).

## 4. Work in Progress
Tidak ada. Penyelesaian 6 entri tersisa tuntas.

## 5. Pending Work
- LOW (pemeliharaan & update konten bertahap oleh pemilik): tambah Rating Pribadi & Dateng Lagi (`VerdictStrip`), tempat baru, review panjang baru, foto makanan/tempat, atau penggantian nama repo GitHub bila suatu saat ingin mengubah path `/kulinerikuy`.

## 6. Constraints dan Asumsi
- Jangan mengarang alamat, koordinat, jam buka, harga, rating, foto, ulasan, wilayah, atau tautan peta.
- Hanya listing `published` dengan `visited: true` dan minimal satu `mapsLinks` terverifikasi (`https://...`) yang boleh tampil di direktori publik (`D-008`, `D-009`).
- Gaya bahasa mengikuti bagian 6 `docs/DESIGN.md` (`D-019`, tanpa em dash).
- Push setiap perubahan ke GitHub (`origin/main`).

## 7. Next Action
Tunggu keputusan pemilik soal nama publik final (Sprint 8) atau pembaruan konten bertahap (rating/repeat order, foto, atau tempat/cerita baru).
