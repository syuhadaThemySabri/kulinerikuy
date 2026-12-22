# HANDOFF

## 1. Project Context
Direktori kuliner personal Bandung Raya. Astro 5 + Content Layer + GitHub Pages (`base: '/kulinerikuy'`), statis, gratis, mobile-first, ramah lintas usia. Root `D:\Project\Kuliner`. Rencana di `docs/PROJECT_PLAN.md`, arah desain & suara tulisan di `docs/DESIGN.md`.

## 2. Current Status
Sprint 0, Sprint 1, Sprint 2, dan Sprint 3 selesai. Seluruh komponen sistem desain Sprint 3 (`TagBadge`, `LocationMeta`, `PlaceCard`, `CategoryCard`, `SearchFilterBar`, `StateNotice`) sudah dibangun, dipakai ulang di beranda & 404, diuji interaktif lewat `/kulinerikuy/komponen/` pada 3 ukuran layar serta 2 tema, dan di-push ke `origin/main`.

## 3. Verified Findings
- `npm run verify:migration` -> OK (74 file `src/content/places/*.md` valid).
- `npm run build` (`astro check && astro build`) -> `0 errors, 0 warnings, 0 hints` pada 21 file; menghasilkan `/index.html`, `/komponen/index.html`, dan `/404.html`.
- Uji peramban (`1280x800`, `768x900`, `375x812`) pada `/kulinerikuy/` dan `/kulinerikuy/komponen/` lulus: pencarian kata kunci (nama, menu, jalan, dan label tag seperti `"gang"`), filter kategori, filter area populer, tombol reset & empty state filter, kartu multi-cabang tanpa foto, pengalih Mode Siang/Malam, fokus keyboard, sasaran sentuh >= 44px, 0 overflow horizontal, dan 0 error konsol.
- Keputusan `D-021` tercatat: pengisian `mapsLinks` boleh ditahan sementara selama pembangunan Sprint 3-7, dan catatan harga/skor pribadi di `Review panjang.txt` akan ditulis utuh sebagai opini pribadi di artikel cerita Sprint 6.

## 4. Work in Progress
Tidak ada. Sprint 3 tuntas.

## 5. Pending Work
- HIGH: persetujuan pemilik atas hasil Sprint 3 untuk lanjut ke Sprint 4 (Homepage penuh & halaman Direktori `/direktori/` untuk semua listing `published`, lengkap dengan pencarian, filter kategori/area, kombinasi filter + reset, dan empty state jujur ketika belum ada listing berstatus `published`).
- MEDIUM (Sprint 5): halaman detail listing `/tempat/[slug]/`, pembedaan lokasi terverifikasi vs belum terverifikasi, penanganan multi-cabang, dan halaman kategori `/kategori/[id]/`.
- MEDIUM (Sprint 6): halaman daftar & detail cerita panjang `/cerita/` dari 5 ulasan di `data/source/REVIEW_PANJANG.txt` (memuat harga & skor pribadi sebagai opini di teks cerita sesuai `D-021`).
- LOW (dipasok pemilik bertahap kapan saja siap tayang): pengisian `mapsLinks` di `src/content/places/*.md`, koreksi `proposedArea` -> `area`, nama asli `Lomie Telkom`, nama publik, keputusan Sumedang.

## 6. Constraints dan Asumsi
- Jangan mengarang alamat, koordinat, jam buka, harga, rating, foto, ulasan, wilayah, atau tautan peta.
- Hanya listing `published` dengan `visited: true` dan minimal satu `mapsLinks` terverifikasi (`https://...`) yang boleh tampil di direktori publik (`D-008`, `D-009`).
- Gaya bahasa mengikuti bagian 6 `docs/DESIGN.md` (`D-019`, tanpa em dash).
- Push setiap perubahan ke GitHub (`origin/main`).

## 7. Next Action
Tunggu konfirmasi pemilik proyek untuk memulai Sprint 4 (membangun halaman Direktori utama `/direktori/` dan menyempurnakan Homepage menggunakan komponen Sprint 3, sambil tetap menahan listing `needs_review` agar tidak bocor ke publik).
