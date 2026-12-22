# HANDOFF

## 1. Project Context
Direktori kuliner personal Bandung Raya. Astro 5 + Content Layer + GitHub Pages (`base: '/kulinerikuy'`), statis, gratis, mobile-first, ramah lintas usia. Root `D:\Project\Kuliner`. Rencana di `docs/PROJECT_PLAN.md`, arah desain & suara tulisan di `docs/DESIGN.md`.

## 2. Current Status
Sprint 0 sampai Sprint 6 selesai. Fitur penilaian pribadi (`VerdictStrip`: rating `x/5` & `Dateng lagi? Ya/Tidak` sesuai `D-022`), 5 artikel ulasan panjang dari `REVIEW_PANJANG.txt` di `src/content/stories/`, halaman daftar `/kulinerikuy/cerita/` & detail `/kulinerikuy/cerita/[slug]/`, serta pratinjau cerita di Beranda sudah selesai diverifikasi dan di-push ke `origin/main`.

## 3. Verified Findings
- `npm run verify:migration` -> OK (74 file `src/content/places/*.md` valid).
- `npm run build` (`astro check && astro build`) -> `0 errors, 0 warnings, 0 hints` pada 27 file; membangun 19 halaman statis (`/index.html`, `/direktori/index.html`, `/cerita/index.html`, 5 halaman `/cerita/<slug>/index.html`, 9 halaman `/kategori/<id>/index.html`, `/komponen/index.html`, `/404.html`, plus template `/tempat/[slug]/`).
- Pemeriksaan HTML statis & probe `astro preview` pada seluruh 19 rute lulus HTTP 200 dengan 0 em dash, 0 broken link ke `/tempat/` sebelum `published`, judul unik, dan landmark semantik lengkap.

## 4. Work in Progress
Tidak ada. Sprint 6 tuntas.

## 5. Pending Work
- HIGH: persetujuan pemilik atas hasil Sprint 6 untuk lanjut ke Sprint 7 (SEO dasar Open Graph, sitemap & robots.txt, audit responsivitas/aksesibilitas/performa, dan cek broken link menyeluruh).
- MEDIUM (paralel saat pemilik siap): sinkronisasi balik hasil isian `data/kuliner_bandung_maps_crosscheck.xlsx` (termasuk opsional kolom `personalRating` dan `wouldRevisit`) ke `src/content/places/*.md` untuk mulai menayangkan listing `published`.
- LOW (dipasok pemilik bertahap sebelum peluncuran Sprint 8): koreksi `proposedArea` -> `area`, nama asli `Lomie Telkom`, nama publik final, keputusan Sumedang.

## 6. Constraints dan Asumsi
- Jangan mengarang alamat, koordinat, jam buka, harga, rating, foto, ulasan, wilayah, atau tautan peta.
- Hanya listing `published` dengan `visited: true` dan minimal satu `mapsLinks` terverifikasi (`https://...`) yang boleh tampil di direktori publik (`D-008`, `D-009`).
- Gaya bahasa mengikuti bagian 6 `docs/DESIGN.md` (`D-019`, tanpa em dash).
- Push setiap perubahan ke GitHub (`origin/main`).

## 7. Next Action
Tunggu konfirmasi pemilik proyek untuk memulai Sprint 7 (audit responsivitas, aksesibilitas, SEO/Open Graph, sitemap & robots.txt), atau sinkronisasi data dari `data/kuliner_bandung_maps_crosscheck.xlsx` jika pemilik sudah siap menayangkan sebagian tempat.
