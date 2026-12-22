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
- Sprint 6: selesai pada 2026-12-22 (komponen `VerdictStrip.astro` untuk rating pribadi `x/5` & keputusan dateng lagi `Ya/Tidak` sesuai `D-022`, 5 artikel cerita di `src/content/stories/` hasil format rapi dari `REVIEW_PANJANG.txt` yang tertaut ke `places`, halaman daftar `/kulinerikuy/cerita/` & detail `/kulinerikuy/cerita/[slug]/`, seksi pratinjau cerita di Beranda, serta pembaruan navigasi `Cerita` di header/footer).
- Sprint 7: belum dimulai, menunggu persetujuan pemilik atas hasil Sprint 6.

## Struktur saat ini
- `astro.config.mjs`, `package.json`, `package-lock.json`, `tsconfig.json`, `.github/workflows/deploy.yml`.
- `src/content.config.ts`: definisi koleksi `places` dan `stories`.
- `src/data/`: `site.ts`, `categories.ts`, `tags.ts`, `schemas.ts`, `validatePlaces.ts`.
- `src/content/places/`: 74 file Markdown hasil migrasi (`<id>.md`), seluruhnya `visited: true`, `locationStatus: unverified`, `contentStatus: needs_review`, `mapsLinks: []` (5 tempat sudah tertaut ke `storySlug` dan 4 di antaranya memuat `personalRating` eksplisit dari `REVIEW_PANJANG.txt`).
- `src/content/stories/`: 5 artikel cerita panjang (`mie-123.md`, `bakmi-aseu.md`, `tsukamie-noodle-bar.md`, `mie-baso-pangsit-miskam.md`, `mie-baso-bintang-avon.md`) berstatus `published`.
- `src/components/`: `SiteHeader.astro`, `SiteFooter.astro`, `TagBadge.astro`, `LocationMeta.astro`, `VerdictStrip.astro`, `PlaceCard.astro`, `CategoryCard.astro`, `SearchFilterBar.astro`, `StateNotice.astro`.
- `src/layouts/BaseLayout.astro`, `src/styles/global.css`.
- `src/pages/`: `index.astro`, `direktori.astro`, `cerita/index.astro`, `cerita/[slug].astro` (5 rute statis), `kategori/[id].astro` (9 rute statis), `tempat/[slug].astro` (otomatis terbit untuk listing `published`), `komponen.astro` (`noindex`), `404.astro`.
- `data/`: `inventory.json`, `inventory.csv`, `kuliner_bandung_maps_crosscheck.xlsx` (workbook cross-check & pengisian manual Google Maps berkapasitas 499 tempat + 299 baris cabang tambahan).
- `data/source/`: `KULINERIKUY.txt` dan `REVIEW_PANJANG.txt`.
- `scripts/`: `sprint0_build_inventory.py`, `sprint0_verify_inventory.py`, `sprint2_migrate_places.py`, `sprint2_verify_migration.mjs`, `export_maps_workbook.py`.
- `docs/`: `PROJECT_PLAN.md`, `DESIGN.md`, `DATA_AUDIT.md`, `OPEN_QUESTIONS.md`.

## Fakta terverifikasi
- `npm run verify:migration` -> OK.
- `npm run build` (`astro check && astro build`) -> `0 errors, 0 warnings, 0 hints` pada 27 file Astro/TS; membangun 19 halaman statis (`/index.html`, `/direktori/index.html`, `/cerita/index.html`, 5 halaman `/cerita/<slug>/index.html`, 9 halaman `/kategori/<id>/index.html`, `/komponen/index.html`, `/404.html`, plus template `/tempat/[slug]/`).
- Pemeriksaan HTML statis & pratinjau `astro preview` pada seluruh 19 rute lulus HTTP 200: 0 karakter em dash, 0 tautan rusak ke `/tempat/` sebelum `published`, `VerdictStrip` (`Ya` & `Tidak`) terverifikasi di `/komponen/`, judul unik, dan landmark semantik lengkap.

## Isu dan pertanyaan terbuka
- Lihat `docs/OPEN_QUESTIONS.md` bagian Masih terbuka (4 butir, tidak memblokir Sprint 4). Pengisian `mapsLinks` dapat ditahan sementara dan dicicil saat pemilik siap mempublikasikan listing (`D-021`).

## Aturan aktif
- Tidak mengarang data. Push setiap perubahan ke GitHub (`origin/main`). Antislop mode `DURING` dan kalibrasi suara `Review panjang.txt` (`D-019`) aktif tanpa karakter em dash.
