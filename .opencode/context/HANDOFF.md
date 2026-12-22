# HANDOFF

## 1. Project Context
Direktori kuliner personal Bandung Raya. Astro 5 + Content Layer + GitHub Pages (`base: '/kulinerikuy'`), statis, gratis, mobile-first, ramah lintas usia. Root `D:\Project\Kuliner`. Rencana di `docs/PROJECT_PLAN.md`, arah desain & suara tulisan di `docs/DESIGN.md`.

## 2. Current Status
Sprint 0 sampai Sprint 5 selesai. Halaman 9 kategori (`/kulinerikuy/kategori/[id]/`), halaman detail tempat (`/kulinerikuy/tempat/[slug]/`), pembaruan `LocationMeta` (pembedaan status lokasi, multi-cabang, dan catatan operasional jujur), serta perbaikan top bar 1 baris di kedua tema sudah selesai diverifikasi dan di-push ke `origin/main`.

## 3. Verified Findings
- `npm run verify:migration` -> OK (74 file `src/content/places/*.md` valid).
- `npm run build` (`astro check && astro build`) -> `0 errors, 0 warnings, 0 hints` pada 24 file; membangun 13 halaman statis (`/index.html`, `/direktori/index.html`, 9 halaman `/kategori/<id>/index.html`, `/komponen/index.html`, `/404.html`, plus template `/tempat/[slug]/`).
- Pemeriksaan HTML statis & probe `astro preview` pada seluruh 13 rute lulus HTTP 200 dengan 0 em dash, 0 kebocoran `needs_review`, judul unik, dan landmark semantik lengkap.

## 4. Work in Progress
Tidak ada. Sprint 5 tuntas.

## 5. Pending Work
- HIGH: persetujuan pemilik atas hasil Sprint 5 untuk lanjut ke Sprint 6 (halaman daftar & detail cerita panjang `/cerita/` dari 5 ulasan di `data/source/REVIEW_PANJANG.txt`, memuat kisaran harga & skor pribadi sebagai opini di dalam teks cerita sesuai `D-021`).
- MEDIUM (Sprint 7): halaman Tentang/Prinsip Kurasi (`/tentang/`), SEO dasar (Open Graph, sitemap, robots.txt), dan audit aksesibilitas/performa.
- MEDIUM (paralel saat pemilik siap): sinkronisasi balik hasil isian `data/kuliner_bandung_maps_crosscheck.xlsx` ke `src/content/places/*.md` untuk mulai menayangkan listing `published`.
- LOW (dipasok pemilik bertahap sebelum peluncuran): koreksi `proposedArea` -> `area`, nama asli `Lomie Telkom`, nama publik final, keputusan Sumedang.

## 6. Constraints dan Asumsi
- Jangan mengarang alamat, koordinat, jam buka, harga, rating, foto, ulasan, wilayah, atau tautan peta.
- Hanya listing `published` dengan `visited: true` dan minimal satu `mapsLinks` terverifikasi (`https://...`) yang boleh tampil di direktori publik (`D-008`, `D-009`).
- Gaya bahasa mengikuti bagian 6 `docs/DESIGN.md` (`D-019`, tanpa em dash).
- Push setiap perubahan ke GitHub (`origin/main`).

## 7. Next Action
Tunggu konfirmasi pemilik proyek untuk memulai Sprint 6 (halaman cerita & ulasan panjang `/cerita/` dari `data/source/REVIEW_PANJANG.txt`), atau impor data dari `data/kuliner_bandung_maps_crosscheck.xlsx` bila pemilik sudah mulai mengisi link Google Maps.
