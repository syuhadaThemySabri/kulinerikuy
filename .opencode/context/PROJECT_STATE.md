# PROJECT_STATE

Terakhir diperbarui: 2026-12-22

## Identitas
- Proyek: direktori kuliner personal Bandung Raya (nama publik belum diputuskan, nama sementara `Bandung Food Guide` di `src/data/site.ts`).
- Root: `D:\Project\Kuliner`
- Repo: branch `main`, remote `origin` = https://github.com/syuhadaThemySabri/kulinerikuy.git.
- Rencana utama: `PROJECT_PLAN_DIREKTORI_KULINER_BANDUNG_RAYA.md` (salinan aktif + addendum yang sudah dirapikan di `docs/PROJECT_PLAN.md`).

## Stack
- Astro 5 (`astro` ^5.16.0) + TypeScript (`@astrojs/check`, `typescript`) + paket font lokal OFL (`@fontsource-variable/fraunces`, `@fontsource-variable/plus-jakarta-sans`) + GitHub Pages (`base: '/kulinerikuy'`).
- Terverifikasi di mesin: Python 3.15.0, Node v24.22.0, npm 12.2.3.

## Fase
- Sprint 0: selesai dan disetujui pemilik proyek pada 2026-12-18 (`8b4ddde`).
- Sprint 1: selesai pada 2026-12-22 (fondasi Astro, workflow GitHub Actions `.github/workflows/deploy.yml`, arah desain `docs/DESIGN.md`, halaman fondasi & 404 terverifikasi build serta uji klik peramban).
- Sprint 2: belum dimulai, menunggu persetujuan pemilik atas hasil Sprint 1.

## Struktur saat ini
- `astro.config.mjs`, `package.json`, `package-lock.json`, `tsconfig.json`.
- `.github/workflows/deploy.yml`: build dan deploy otomatis ke GitHub Pages (`withastro/action@v6` + `actions/deploy-pages@v4`).
- `public/favicon.svg`, `public/images/.gitkeep`.
- `src/content.config.ts`, `src/content/places/.gitkeep`, `src/content/stories/.gitkeep`.
- `src/data/site.ts`, `src/data/categories.ts`.
- `src/styles/global.css`, `src/layouts/BaseLayout.astro`, `src/components/SiteHeader.astro`, `src/components/SiteFooter.astro`, `src/pages/index.astro`, `src/pages/404.astro`.
- `data/source/KULINERIKUY.txt` (72 entri mentah utuh), `data/inventory.json` & `data/inventory.csv` (74 entri).
- `docs/PROJECT_PLAN.md`, `docs/DESIGN.md`, `docs/DATA_AUDIT.md`, `docs/OPEN_QUESTIONS.md`.
- `scripts/sprint0_build_inventory.py`, `scripts/sprint0_verify_inventory.py`.
- `.opencode/context/`: checkpoint proyek.

## Fakta terverifikasi
- `npm run verify:inventory` -> OK (74 entri total: 72 sumber + 2 tambahan pemilik; `bolen-lilit-yogya` dan `bolen-kartika-sari` terpisah sebagai dua entitas berbeda sesuai D-017).
- `npm run build` (`astro check && astro build`) -> 0 errors, 0 warnings, 0 hints; menghasilkan `dist/index.html` dan `dist/404.html` dengan seluruh aset mengarah ke `/kulinerikuy/`.
- Uji peramban lokal pada `http://127.0.0.1:4321/kulinerikuy/` dan `/kulinerikuy/404.html` lulus di desktop (`1280x800`), tablet (`768x900`), dan ponsel (`375x812`): 0 error konsol, 0 overflow horizontal, semua sasaran sentuh >= 44px, pengalih tema terang/gelap dan navigasi keyboard berfungsi.
- Tidak ada listing berstatus `needs_review` atau `unverified` yang dipublikasikan pada halaman fondasi Sprint 1.

## Isu dan pertanyaan terbuka
- Lihat `docs/OPEN_QUESTIONS.md` bagian Masih terbuka (detail 2 entri tambahan, teks 5 ulasan panjang, koreksi `proposedArea`, pengisian `mapsUrl` multi-cabang, kalibrasi desain sebelum Sprint 3 bila perlu, serta nama publik & Sumedang).
- Agar workflow GitHub Pages melakukan deploy otomatis di GitHub, pemilik perlu memastikan pengaturan repositori **Settings > Pages > Build and deployment > Source** diatur ke **GitHub Actions** saat siap menayangkan halaman fondasi.

## Aturan aktif
- Tidak mengarang data. Push perubahan ke GitHub sesuai instruksi pemilik (2026-12-22). Antislop mode `DURING` aktif tanpa karakter em dash pada teks yang ditulis agen.
