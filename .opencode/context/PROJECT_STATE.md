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
- Sprint 7: selesai (`22e4b28`).
- Sprint 8 (Tahap 1 — Sinkronisasi Data): selesai pada 2026-12-23 (`scripts/sync_from_excel.py` & `scripts/verify_places.mjs` dibangun; 68 dari 74 tempat sudah tersinkron dari Excel dengan tautan Google Maps valid ke status `published` & `verified`, 8 nama tempat dikoreksi, 6 tempat tanpa link Maps tetap aman di `needs_review`).
- Sprint 8 (Tahap 3 — Penyelesaian 6 entri tersisa): selesai pada 2026-12-26 (`D-024`: 3 tempat dihapus dari daftar aktif yaitu `d-okeh`, `reds-dipo-seafood`, dan `taiyaki-bungeoppang`; 3 tempat lainnya yaitu `lomie-telkom`, `mie-baso-pangsit-miskam`, dan `baso-tahu-pak-ade` resmi `published` memakai patokan lokasi catatan awal dengan penanda jujur `unverified`). Total **71 dari 71 tempat aktif kini `published`**.
- Sprint 8 (Peluncuran Final): tinggal menunggu keputusan nama publik final (menggantikan sementara `Bandung Food Guide`) dan pembaruan konten bertahap sesuai kebutuhan pemilik.

## Struktur saat ini
- `astro.config.mjs`, `package.json`, `package-lock.json`, `tsconfig.json`, `.github/workflows/deploy.yml`.
- `src/content.config.ts`: definisi koleksi `places` dan `stories`.
- `src/data/`: `site.ts`, `categories.ts`, `tags.ts`, `schemas.ts`, `validatePlaces.ts`.
- `src/content/places/`: 71 file Markdown (`<id>.md`): **71 `published`** (**68 `verified`** dengan titik Google Maps + `addressText` sesuai `D-023`, dan **3 `unverified`** dengan pengecualian `allowPublishWithoutMaps: true` sesuai `D-024`), tersebar di **17 area populer**, seluruhnya `visited: true`, 5 tertaut ke `storySlug`, 4 memuat `personalRating` eksplisit.
- `src/content/stories/`: 5 artikel cerita panjang (`mie-123.md`, `bakmi-aseu.md`, `tsukamie-noodle-bar.md`, `mie-baso-pangsit-miskam.md`, `mie-baso-bintang-avon.md`) berstatus `published`.
- `src/components/`: `SiteHeader.astro`, `SiteFooter.astro`, `TagBadge.astro`, `LocationMeta.astro`, `VerdictStrip.astro`, `PlaceCard.astro`, `CategoryCard.astro`, `SearchFilterBar.astro`, `StateNotice.astro`.
- `src/layouts/BaseLayout.astro`, `src/styles/global.css`.
- `src/pages/`: `index.astro`, `direktori.astro`, `cerita/index.astro`, `cerita/[slug].astro` (5 rute statis), `kategori/[id].astro` (9 rute statis), `tempat/[slug].astro` (otomatis terbit untuk listing `published`), `tentang.astro`, `sitemap.xml.ts`, `komponen.astro` (`noindex`), `404.astro`.
- `public/`: `favicon.svg`, `robots.txt`, `.nojekyll`.
- `scripts/`: `sprint0_build_inventory.py`, `sprint0_verify_inventory.py`, `sprint2_migrate_places.py`, `sprint2_verify_migration.mjs`, `export_maps_workbook.py`, `sprint7_audit.mjs`.
- `docs/`: `PROJECT_PLAN.md`, `DESIGN.md`, `DATA_AUDIT.md`, `OPEN_QUESTIONS.md`.

## Fakta terverifikasi
- `npm run verify:places` -> OK (71 file valid: 71 published, 0 needs_review, 68 URL Google Maps unik).
- `npm run build` (`astro check && astro build`) -> `0 errors, 0 warnings, 0 hints`; membangun **91 halaman HTML** + `/sitemap.xml`.
- `npm run audit:site` -> `Audit Sprint 7 OK`: **91 halaman HTML valid**, 89 URL di `sitemap.xml`, `robots.txt` & `.nojekyll` tersedia, 0 em dash, 0 broken link.

## Isu dan pertanyaan terbuka
- Lihat `docs/OPEN_QUESTIONS.md` bagian Masih terbuka (4 butir, tidak memblokir Sprint 4). Pengisian `mapsLinks` dapat ditahan sementara dan dicicil saat pemilik siap mempublikasikan listing (`D-021`).

## Aturan aktif
- Tidak mengarang data. Push setiap perubahan ke GitHub (`origin/main`). Antislop mode `DURING` dan kalibrasi suara `Review panjang.txt` (`D-019`) aktif tanpa karakter em dash.
