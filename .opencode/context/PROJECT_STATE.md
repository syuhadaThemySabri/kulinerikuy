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
- Sprint 3: selesai pada 2026-12-22 (sistem desain token spacing/form di `global.css`, komponen reusable `TagBadge`, `LocationMeta`, `PlaceCard` tanpa ketergantungan foto, `CategoryCard`, `SearchFilterBar`, `StateNotice`, serta katalog uji komponen di `/kulinerikuy/komponen/`).
- Sprint 4: belum dimulai, menunggu persetujuan pemilik atas hasil Sprint 3.

## Struktur saat ini
- `astro.config.mjs`, `package.json`, `package-lock.json`, `tsconfig.json`, `.github/workflows/deploy.yml`.
- `src/content.config.ts`: definisi koleksi `places` dan `stories`.
- `src/data/`: `site.ts`, `categories.ts`, `tags.ts`, `schemas.ts`, `validatePlaces.ts`.
- `src/content/places/`: 74 file Markdown hasil migrasi (`<id>.md`), seluruhnya `visited: true`, `locationStatus: unverified`, `contentStatus: needs_review`, `mapsLinks: []`.
- `src/components/`: `SiteHeader.astro`, `SiteFooter.astro`, `TagBadge.astro`, `LocationMeta.astro`, `PlaceCard.astro`, `CategoryCard.astro`, `SearchFilterBar.astro`, `StateNotice.astro`.
- `src/layouts/BaseLayout.astro`, `src/styles/global.css`.
- `src/pages/`: `index.astro`, `komponen.astro` (`noindex`), `404.astro`.
- `data/source/`: `KULINERIKUY.txt` dan `REVIEW_PANJANG.txt`.
- `scripts/`: `sprint0_build_inventory.py`, `sprint0_verify_inventory.py`, `sprint2_migrate_places.py`, `sprint2_verify_migration.mjs`.
- `docs/`: `PROJECT_PLAN.md`, `DESIGN.md`, `DATA_AUDIT.md`, `OPEN_QUESTIONS.md`.

## Fakta terverifikasi
- `npm run verify:migration` -> OK.
- `npm run build` (`astro check && astro build`) -> `0 errors, 0 warnings, 0 hints` pada 21 file Astro/TS; membangun `/index.html`, `/komponen/index.html`, dan `/404.html`.
- Uji klik dan responsivitas di peramban (`1280x800`, `768x900`, `375x812`) pada `/kulinerikuy/` dan `/kulinerikuy/komponen/` lulus: pencarian kata kunci (termasuk tag karakter seperti `"gang"` dan menu `"sambal mangga"`), filter kategori, filter area, tombol reset, empty state filter, kartu multi-cabang tanpa foto, pengalih Mode Siang/Malam, fokus keyboard, sasaran sentuh >= 44px, 0 overflow horizontal, dan 0 error konsol.

## Isu dan pertanyaan terbuka
- Lihat `docs/OPEN_QUESTIONS.md` bagian Masih terbuka (4 butir, tidak memblokir Sprint 4). Pengisian `mapsLinks` dapat ditahan sementara dan dicicil saat pemilik siap mempublikasikan listing (`D-021`).

## Aturan aktif
- Tidak mengarang data. Push setiap perubahan ke GitHub (`origin/main`). Antislop mode `DURING` dan kalibrasi suara `Review panjang.txt` (`D-019`) aktif tanpa karakter em dash.
