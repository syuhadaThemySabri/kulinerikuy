# HANDOFF

## 1. Project Context
Direktori kuliner personal Bandung Raya. Astro 5 + Content Layer + GitHub Pages (`base: '/kulinerikuy'`), statis, gratis, mobile-first, ramah lintas usia. Root `D:\Project\Kuliner`. Rencana di `docs/PROJECT_PLAN.md`, arah desain & suara tulisan di `docs/DESIGN.md`.

## 2. Current Status
Seluruh **71 tempat aktif kini 100% `published`**: 68 tempat dengan titik Google Maps terverifikasi (`D-023`) dan 3 tempat (`lomie-telkom`, `mie-baso-pangsit-miskam`, `baso-tahu-pak-ade`) dengan patokan lokasi catatan awal (`D-024`). Tiga entri lain (`d-okeh`, `reds-dipo-seafood`, `taiyaki-bungeoppang`) telah dihapus dari daftar aktif.

## 3. Verified Findings
- `npm run verify:places` -> OK (71 file valid: 71 published, 0 needs_review, 68 URL Maps unik).
- `npm run build` (`astro check && astro build`) -> `0 errors, 0 warnings, 0 hints`; membangun **91 halaman HTML** + `/sitemap.xml`.
- `npm run audit:site` -> OK (91 halaman HTML valid, 89 URL di `sitemap.xml`, 0 em dash, 0 broken link).

## 4. Work in Progress
Tidak ada. Penyelesaian 6 entri tersisa tuntas.

## 5. Pending Work
- MEDIUM (Sprint 8 sebelum peluncuran final): keputusan nama publik final (menggantikan sementara `Bandung Food Guide`).
- LOW (opsional bertahap oleh pemilik): tambah Rating Pribadi & Dateng Lagi (`VerdictStrip`), tempat baru, review panjang baru, atau foto makanan/tempat.

## 6. Constraints dan Asumsi
- Jangan mengarang alamat, koordinat, jam buka, harga, rating, foto, ulasan, wilayah, atau tautan peta.
- Hanya listing `published` dengan `visited: true` dan minimal satu `mapsLinks` terverifikasi (`https://...`) yang boleh tampil di direktori publik (`D-008`, `D-009`).
- Gaya bahasa mengikuti bagian 6 `docs/DESIGN.md` (`D-019`, tanpa em dash).
- Push setiap perubahan ke GitHub (`origin/main`).

## 7. Next Action
Tunggu keputusan pemilik soal nama publik final (Sprint 8) atau pembaruan konten bertahap (rating/repeat order, foto, atau tempat/cerita baru).
