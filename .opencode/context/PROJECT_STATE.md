# PROJECT_STATE

Terakhir diperbarui: 2026-12-22

## Identitas
- Proyek: direktori kuliner personal Bandung Raya (nama publik belum diputuskan, nama sementara `Bandung Food Guide` di `src/data/site.ts`).
- Root: `D:\Project\Kuliner`
- Repo: branch `main`, remote `origin` = https://github.com/syuhadaThemySabri/kulinerikuy.git.
- Rencana utama: `PROJECT_PLAN_DIREKTORI_KULINER_BANDUNG_RAYA.md` (salinan aktif + addendum di `docs/PROJECT_PLAN.md`).
- Arah desain & kalibrasi suara: `docs/DESIGN.md` (bagian 1-5 visual & aksesibilitas, bagian 6 suara percakapan dari `Review panjang.txt`).

## Stack
- Astro 5 (`astro` ^5.16.0) + Content Layer (`glob` loader & Zod `astro/zod`) + TypeScript + paket font lokal OFL (`@fontsource-variable/fraunces`, `@fontsource-variable/plus-jakarta-sans`) + GitHub Pages (`base: '/kulinerikuy'`).
- Terverifikasi di mesin: Python 3.15.0, Node v24.22.0, npm 12.2.3.

## Fase
- Sprint 0: selesai dan disetujui (`8b4ddde`).
- Sprint 1: selesai dan tampilan disetujui pemilik proyek (`40a7441`).
- Sprint 2: selesai pada 2026-12-22 (kalibrasi gaya bahasa UI sesuai `Review panjang.txt`, skema koleksi `places` + `stories` + `tags`, migrasi 74 listing ke `src/content/places/*.md`, validasi build otomatis & uji skema).
- Sprint 3: belum dimulai, menunggu persetujuan pemilik atas hasil Sprint 2.

## Struktur saat ini
- `astro.config.mjs`, `package.json`, `package-lock.json`, `tsconfig.json`, `.github/workflows/deploy.yml`.
- `src/content.config.ts`: definisi koleksi `places` dan `stories` (dengan `reference('places')`).
- `src/data/`: `site.ts`, `categories.ts`, `tags.ts`, `schemas.ts`, `validatePlaces.ts`.
- `src/content/places/`: 74 file Markdown hasil migrasi (`<id>.md`), seluruhnya `visited: true`, `locationStatus: unverified`, `contentStatus: needs_review`, `mapsLinks: []`.
- `src/content/stories/`: siap untuk pemformatan 5 cerita panjang pada Sprint 6.
- `src/styles/global.css`, `src/layouts/BaseLayout.astro`, `src/components/SiteHeader.astro`, `src/components/SiteFooter.astro`, `src/pages/index.astro`, `src/pages/404.astro`.
- `data/source/`: `KULINERIKUY.txt` (72 entri) dan `REVIEW_PANJANG.txt` (salinan utuh `Review panjang.txt`, 5 ulasan panjang).
- `data/inventory.json`, `data/inventory.csv`: artefak audit Sprint 0.
- `scripts/`: `sprint0_build_inventory.py`, `sprint0_verify_inventory.py`, `sprint2_migrate_places.py`, `sprint2_verify_migration.mjs`.
- `docs/`: `PROJECT_PLAN.md`, `DESIGN.md`, `DATA_AUDIT.md`, `OPEN_QUESTIONS.md`.

## Fakta terverifikasi
- `npm run verify:inventory` -> OK.
- `npm run verify:migration` -> OK (74 file `src/content/places/*.md` valid terhadap `placeSchema`, cocok baris demi baris dengan `KULINERIKUY.txt` & `inventory.json`, `bolen-lilit-yogya` dan `bolen-kartika-sari` terpisah, 7 uji negatif skema tertolak sesuai aturan termasuk blokir `published` tanpa `mapsLinks` terverifikasi, serta uji multi-cabang lulus).
- `npm run build` (`astro check && astro build`) -> `0 errors, 0 warnings, 0 hints`; hitungan di beranda ditarik langsung dari `getCollection('places')` (74 tempat, 9 kategori, 5 draf review panjang, 0 tayang publik).
- Uji klik dan responsivitas di peramban (`1280x800`, `768x900`, `375x812`) lulus dengan 0 error konsol dan 0 overflow horizontal.

## Isu dan pertanyaan terbuka
- Lihat `docs/OPEN_QUESTIONS.md` bagian Masih terbuka (5 butir, tidak memblokir Sprint 3).

## Aturan aktif
- Tidak mengarang data. Push setiap perubahan ke GitHub (`origin/main`). Antislop mode `DURING` dan kalibrasi suara `Review panjang.txt` (`D-019`) aktif tanpa karakter em dash.
