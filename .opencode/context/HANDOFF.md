# HANDOFF

## 1. Project Context
Direktori kuliner personal Bandung Raya. Astro 5 + Content Layer + GitHub Pages (`base: '/kulinerikuy'`), statis, gratis, mobile-first, ramah lintas usia. Root `D:\Project\Kuliner`. Rencana di `docs/PROJECT_PLAN.md`, arah desain & suara tulisan di `docs/DESIGN.md`.

## 2. Current Status
Sprint 0, Sprint 1, Sprint 2, Sprint 3, dan Sprint 4 selesai. Halaman Direktori utama `/kulinerikuy/direktori/` dan Homepage penuh (dengan pencarian langsung, 9 kategori tertaut ke direktori, serta blok tempat pilihan untuk listing `published`) sudah dibangun, diverifikasi, dan di-push ke `origin/main` bersama workbook Excel cross-check Google Maps (`data/kuliner_bandung_maps_crosscheck.xlsx`).

## 3. Verified Findings
- `npm run verify:migration` -> OK (74 file `src/content/places/*.md` valid).
- `npm run build` (`astro check && astro build`) -> `0 errors, 0 warnings, 0 hints` pada 22 file; menghasilkan `/index.html`, `/direktori/index.html`, `/komponen/index.html`, dan `/404.html`.
- Pemeriksaan HTML statis & probe `astro preview` lulus: HTTP 200 di seluruh rute (`/kulinerikuy/`, `/kulinerikuy/direktori/`, `/kulinerikuy/direktori/?kategori=mie-miean`, `/kulinerikuy/komponen/`, `/kulinerikuy/404.html`), 0 karakter em dash, 0 kebocoran data `needs_review`, 9 tautan kategori valid, semua input/select memiliki `<label>`, dan judul halaman unik.
- Workbook `data/kuliner_bandung_maps_crosscheck.xlsx` terverifikasi valid XML (3 sheet, kapasitas 499 tempat + 299 cabang tambahan) untuk pemilik mencicil tautan Google Maps secara paralel.

## 4. Work in Progress
Tidak ada. Sprint 4 tuntas.

## 5. Pending Work
- HIGH: persetujuan pemilik atas hasil Sprint 4 untuk lanjut ke Sprint 5 (halaman detail listing `/tempat/[slug]/`, pembedaan lokasi terverifikasi vs belum terverifikasi, penanganan multi-cabang, dan halaman kategori `/kategori/[id]/`).
- MEDIUM (Sprint 6): halaman daftar & detail cerita panjang `/cerita/` dari 5 ulasan di `data/source/REVIEW_PANJANG.txt` (memuat harga & skor pribadi sebagai opini di teks cerita sesuai `D-021`).
- MEDIUM (paralel saat pemilik siap): sinkronisasi balik hasil isian `data/kuliner_bandung_maps_crosscheck.xlsx` ke `src/content/places/*.md` untuk mulai menayangkan listing `published`.
- LOW (dipasok pemilik bertahap sebelum peluncuran): koreksi `proposedArea` -> `area`, nama asli `Lomie Telkom`, nama publik final, keputusan Sumedang.

## 6. Constraints dan Asumsi
- Jangan mengarang alamat, koordinat, jam buka, harga, rating, foto, ulasan, wilayah, atau tautan peta.
- Hanya listing `published` dengan `visited: true` dan minimal satu `mapsLinks` terverifikasi (`https://...`) yang boleh tampil di direktori publik (`D-008`, `D-009`).
- Gaya bahasa mengikuti bagian 6 `docs/DESIGN.md` (`D-019`, tanpa em dash).
- Push setiap perubahan ke GitHub (`origin/main`).

## 7. Next Action
Tunggu konfirmasi pemilik proyek untuk memulai Sprint 5 (halaman detail `/tempat/[slug]/` dan halaman kategori `/kategori/[id]/`), atau impor data dari `data/kuliner_bandung_maps_crosscheck.xlsx` bila pemilik sudah mulai mengisi sebagian link Google Maps.
