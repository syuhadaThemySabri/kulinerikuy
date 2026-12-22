# HANDOFF

## 1. Project Context
Direktori kuliner personal Bandung Raya. Astro 5 + Content Layer + GitHub Pages (`base: '/kulinerikuy'`), statis, gratis, mobile-first, ramah lintas usia. Root `D:\Project\Kuliner`. Rencana di `docs/PROJECT_PLAN.md`, arah desain & suara tulisan di `docs/DESIGN.md`.

## 2. Current Status
Sprint 0, Sprint 1, dan Sprint 2 selesai. Gaya bahasa antarmuka sudah dikalibrasi mengikuti `Review panjang.txt` (`D-019`), dan seluruh 74 listing sudah termigrasi ke `src/content/places/*.md` dengan validasi skema saat build (`D-020`), teruji di peramban, serta di-push ke `origin/main`.

## 3. Verified Findings
- `npm run verify:inventory` -> OK (74 entri Sprint 0 utuh).
- `npm run verify:migration` -> OK (74 file `src/content/places/*.md` valid terhadap `placeSchema`, cocok dengan `KULINERIKUY.txt` & `inventory.json`, `bolen-lilit-yogya` != `bolen-kartika-sari`, 7 uji negatif skema tertolak dengan pesan jelas, dan multi-cabang `mapsLinks` lulus).
- `npm run build` (`astro check && astro build`) -> `0 errors, 0 warnings, 0 hints`; beranda menghitung statistik nyata langsung dari `getCollection('places')`.
- Teks 5 ulasan panjang di `Review panjang.txt` sudah diarsipkan utuh ke `data/source/REVIEW_PANJANG.txt`, dan catatan lokasi pemilik untuk `bakmi-aseu` (`Gg. Siti, Karanganyar, Astanaanyar`) serta `mie-baso-pangsit-miskam` (`Jalan Talaga Bodas, Burangrang`) sudah tercatat di file masing-masing.
- Uji klik peramban (`1280x800`, `768x900`, `375x812`, tema terang/gelap, fokus keyboard, menu mobile + `Escape`, halaman 404) lulus tanpa error konsol dan tanpa overflow horizontal.

## 4. Work in Progress
Tidak ada. Sprint 2 tuntas.

## 5. Pending Work
- HIGH: persetujuan pemilik atas gaya bahasa baru dan hasil Sprint 2 untuk lanjut ke Sprint 3 (sistem desain & komponen UI reusable: kartu listing tanpa foto, pencarian/filter, tag, metadata lokasi, empty/not-found state).
- MEDIUM (Sprint 3): bangun komponen UI modular sesuai `docs/DESIGN.md` (termasuk gaya bahasa `D-019` dan aturan `antislop` mode `DURING`).
- LOW (dipasok pemilik bertahap): pengisian `mapsLinks` pada `src/content/places/*.md`, koreksi `proposedArea` -> `area`, kebijakan penampilan harga/skor pribadi dari `Review panjang.txt` untuk Sprint 6, nama asli `Lomie Telkom`, nama publik, keputusan Sumedang.

## 6. Constraints dan Asumsi
- Jangan mengarang alamat, koordinat, jam buka, harga, rating, foto, ulasan, wilayah, atau tautan peta.
- Hanya listing `published` dengan `visited: true` dan minimal satu `mapsLinks` terverifikasi (`https://...`) yang lolos validasi build dan boleh tampil ke publik (`D-008`, `D-009`).
- Gaya bahasa wajib mengikuti bagian 6 `docs/DESIGN.md` (akrab, santai `gue`/`lu` seperti `Review panjang.txt`, jujur, mudah dibaca semua umur, tanpa em dash).
- Push setiap perubahan ke GitHub (`origin/main`).

## 7. Next Action
Tunggu konfirmasi pemilik proyek untuk memulai Sprint 3 (pembangunan komponen UI kartu listing, kategori, filter/pencarian, label/tag, metadata lokasi, dan state kosong/tidak ditemukan).
