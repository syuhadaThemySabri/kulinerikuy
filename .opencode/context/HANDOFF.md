# HANDOFF

## 1. Project Context
Direktori kuliner personal Bandung Raya. Astro 5 + Content Layer + GitHub Pages (`base: '/kulinerikuy'`), statis, gratis, mobile-first, ramah lintas usia. Root `D:\Project\Kuliner`. Rencana di `docs/PROJECT_PLAN.md`, arah desain & suara tulisan di `docs/DESIGN.md`.

## 2. Current Status
Sprint 0 sampai Sprint 7 selesai. Seluruh fitur teknis MVP sudah tuntas: halaman Beranda, Direktori, 9 Kategori, Detail Tempat, Daftar & Detail 5 Cerita, halaman Tentang, strip Rating Pribadi & Dateng Lagi (`VerdictStrip`), SEO/Open Graph, `sitemap.xml`, `robots.txt`, `.nojekyll`, dan audit otomatis (`npm run audit:site`).

## 3. Verified Findings
- `npm run verify:migration` -> OK (74 file valid).
- `npm run build` (`astro check && astro build`) -> `0 errors, 0 warnings, 0 hints` pada 30 file; membangun 20 halaman HTML + `/sitemap.xml`.
- `npm run audit:site` -> OK (20 halaman HTML valid, 467 tautan/aset internal utuh, 18 URL di `sitemap.xml`, `robots.txt` & `.nojekyll` ada, 0 em dash, 0 broken link).
- GitHub Pages: workflow Astro `.github/workflows/deploy.yml` berjalan sukses (`success`); kegagalan di GitHub Mobile berasal dari workflow Jekyll bawaan (`pages build and deployment`) karena Settings > Pages > Source masih belum diubah ke **GitHub Actions**.

## 4. Work in Progress
Tidak ada. Sprint 7 tuntas.

## 5. Pending Work
- HIGH (aksi pemilik di GitHub Web): ubah **Settings > Pages > Build and deployment > Source** ke **GitHub Actions** agar workflow Jekyll bawaan berhenti memicu notifikasi gagal.
- HIGH (Sprint 8 / saat pemilik siap): sinkronisasi balik hasil isian `data/kuliner_bandung_maps_crosscheck.xlsx` (tautan Google Maps, `area`, serta opsional `personalRating` & `wouldRevisit`) ke `src/content/places/*.md` agar listing mulai tayang (`published`).
- MEDIUM (Sprint 8 sebelum peluncuran publik): keputusan nama publik final, nama asli `Lomie Telkom`, dan keputusan cakupan Sumedang.

## 6. Constraints dan Asumsi
- Jangan mengarang alamat, koordinat, jam buka, harga, rating, foto, ulasan, wilayah, atau tautan peta.
- Hanya listing `published` dengan `visited: true` dan minimal satu `mapsLinks` terverifikasi (`https://...`) yang boleh tampil di direktori publik (`D-008`, `D-009`).
- Gaya bahasa mengikuti bagian 6 `docs/DESIGN.md` (`D-019`, tanpa em dash).
- Push setiap perubahan ke GitHub (`origin/main`).

## 7. Next Action
Setelah pemilik mengubah Source GitHub Pages ke `GitHub Actions` dan siap menayangkan sebagian/seluruh tempat dari Excel `data/kuliner_bandung_maps_crosscheck.xlsx`, buat skrip impor Excel -> `src/content/places/*.md` dan jalankan checklist peluncuran Sprint 8.
