# PROJECT_STATE

Terakhir diperbarui: 2026-12-22

## Identitas
- Proyek: direktori kuliner personal Bandung Raya (nama publik belum diputuskan, nama sementara `Bandung Food Guide` di `src/data/site.ts`).
- Root: `D:\Project\Kuliner`
- Repo: branch `main`, remote `origin` = https://github.com/syuhadaThemySabri/kulinerikuy.git.
- Rencana utama: `PROJECT_PLAN_DIREKTORI_KULINER_BANDUNG_RAYA.md` (salinan aktif + addendum di `docs/PROJECT_PLAN.md`).
- Arah desain & kalibrasi suara: `docs/DESIGN.md` (disetujui pemilik proyek pada `D-019` dan `D-021`).

## Stack
- Astro 5 (`astro` ^5.16.0) + Content Layer (`glob` loader & Zod `astro/zod`) + TypeScript + paket font lokal OFL (`@fontsource-variable/fraunces`, `@fontsource-variable/plus-jakarta-sans`) + GitHub Pages (`base: '/kulinerikuy'`).
- Terverifikasi di mesin: Python 3.15.0, Node v24.22.0, npm 12.2.3.

## Fase
- Sprint 0: selesai dan disetujui (`8b4ddde`).
- Sprint 1: selesai dan tampilan disetujui (`40a7441`).
- Sprint 2: selesai dan gaya bahasa baru disetujui (`eecfeb1`).
- Sprint 3: selesai dan disetujui (`673c9d0`).
- Sprint 4: selesai dan disetujui (`0edf7af`, plus perbaikan top bar 1 baris di Mode Siang/Malam pada `7cc814c`).
- Sprint 5: selesai dan disetujui (`592a4c1`).
- Sprint 6: selesai dan disetujui (`db77240`).
- Sprint 7: selesai pada 2026-12-22 (halaman informasi `/kulinerikuy/tentang/` lengkap dengan panduan status lokasi & penilaian pribadi, metadata SEO/Open Graph/Twitter Card & `theme-color` di `BaseLayout.astro`, `src/pages/sitemap.xml.ts`, `public/robots.txt`, `public/.nojekyll`, diagnosis kegagalan workflow Jekyll bawaan GitHub Pages, serta skrip audit otomatis `scripts/sprint7_audit.mjs`).
- Sprint 8: siap dimulai setelah pemilik menyelesaikan pengisian data/tautan Google Maps dan keputusan peluncuran (nama publik, dll.).

## Struktur saat ini
- `astro.config.mjs`, `package.json`, `package-lock.json`, `tsconfig.json`, `.github/workflows/deploy.yml`.
- `src/content.config.ts`: definisi koleksi `places` dan `stories`.
- `src/data/`: `site.ts`, `categories.ts`, `tags.ts`, `schemas.ts`, `validatePlaces.ts`.
- `src/content/places/`: 74 file Markdown hasil migrasi (`<id>.md`), seluruhnya `visited: true`, `locationStatus: unverified`, `contentStatus: needs_review`, `mapsLinks: []` (5 tempat sudah tertaut ke `storySlug` dan 4 di antaranya memuat `personalRating` eksplisit dari `REVIEW_PANJANG.txt`).
- `src/content/stories/`: 5 artikel cerita panjang (`mie-123.md`, `bakmi-aseu.md`, `tsukamie-noodle-bar.md`, `mie-baso-pangsit-miskam.md`, `mie-baso-bintang-avon.md`) berstatus `published`.
- `src/components/`: `SiteHeader.astro`, `SiteFooter.astro`, `TagBadge.astro`, `LocationMeta.astro`, `VerdictStrip.astro`, `PlaceCard.astro`, `CategoryCard.astro`, `SearchFilterBar.astro`, `StateNotice.astro`.
- `src/layouts/BaseLayout.astro`, `src/styles/global.css`.
- `src/pages/`: `index.astro`, `direktori.astro`, `cerita/index.astro`, `cerita/[slug].astro` (5 rute statis), `kategori/[id].astro` (9 rute statis), `tempat/[slug].astro` (otomatis terbit untuk listing `published`), `tentang.astro`, `sitemap.xml.ts`, `komponen.astro` (`noindex`), `404.astro`.
- `public/`: `favicon.svg`, `robots.txt`, `.nojekyll`.
- `scripts/`: `sprint0_build_inventory.py`, `sprint0_verify_inventory.py`, `sprint2_migrate_places.py`, `sprint2_verify_migration.mjs`, `export_maps_workbook.py`, `sprint7_audit.mjs`.
- `docs/`: `PROJECT_PLAN.md`, `DESIGN.md`, `DATA_AUDIT.md`, `OPEN_QUESTIONS.md`.

## Fakta terverifikasi
- `npm run verify:migration` -> OK.
- `npm run build` (`astro check && astro build`) -> `0 errors, 0 warnings, 0 hints` pada 30 file Astro/TS; membangun 20 halaman HTML + `/sitemap.xml`.
- `npm run audit:site` -> `Audit Sprint 7 OK`: 20 halaman HTML valid, 467 tautan/aset internal utuh, 18 URL di `sitemap.xml`, `robots.txt` & `.nojekyll` tersedia, 0 em dash, 0 broken link.
- Diagnosis GitHub Actions: workflow Astro `.github/workflows/deploy.yml` **berhasil** (`success`), sedangkan notifikasi gagal berasal dari workflow Jekyll bawaan (`pages build and deployment`) karena Settings > Pages > Source masih di mode *Deploy from a branch* bukan *GitHub Actions*.

## Isu dan pertanyaan terbuka
- Lihat `docs/OPEN_QUESTIONS.md` bagian Masih terbuka (4 butir, tidak memblokir Sprint 4). Pengisian `mapsLinks` dapat ditahan sementara dan dicicil saat pemilik siap mempublikasikan listing (`D-021`).

## Aturan aktif
- Tidak mengarang data. Push setiap perubahan ke GitHub (`origin/main`). Antislop mode `DURING` dan kalibrasi suara `Review panjang.txt` (`D-019`) aktif tanpa karakter em dash.
