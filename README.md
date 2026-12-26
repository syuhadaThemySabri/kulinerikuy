# Jajanin Bandung

Repositori proyek pribadi untuk situs web direktori kuliner Bandung Raya berisi tempat makan dan minum yang benar-benar pernah dikunjungi serta dicoba langsung oleh pemilik proyek.

> Nama publik resmi situs adalah **Jajanin Bandung** (`src/data/site.ts`), dengan URL GitHub Pages `https://syuhadaThemySabri.github.io/jajaninbandung/` (`base: '/jajaninbandung'`).

## Ringkasan Proyek

- **Konsep:** Panduan kuliner personal dengan penyajian editorial yang hangat, ramah lintas usia, mobile-first, dan tetap nyaman di desktop.
- **Cakupan awal:** Kota Bandung, Kabupaten Bandung, Kabupaten Bandung Barat, dan Kota Cimahi (cakupan Sumedang masih ditunda).
- **Pendekatan teknis:** Situs statis gratis menggunakan Astro dan GitHub Pages, tanpa backend, database berbayar, atau API berbayar.
- **Prinsip data:** Hanya menampilkan tempat yang pernah dicoba dan tidak mengarang alamat, koordinat, jam buka, harga, foto, maupun ulasan.

## Prasyarat Lokal

- **Node.js:** v20.12+ atau v24+ (teruji pada Node.js v24.22.0 dan npm 12.x)
- **Python:** 3.10+ (opsional, hanya untuk menjalankan skrip audit inventaris Sprint 0 di `scripts/`)

## Menjalankan Proyek Secara Lokal

1. Pasang dependensi:
   ```bash
   npm install
   ```
2. Jalankan server pengembangan lokal:
   ```bash
   npm run dev
   ```
   Buka `http://localhost:4321/jajaninbandung/` di peramban.
3. Jalankan pemeriksaan tipe dan build produksi:
   ```bash
   npm run build
   ```
   Hasil build statis tersimpan di folder `dist/`.
4. Pratinjau hasil build produksi secara lokal:
   ```bash
   npm run preview
   ```
5. Verifikasi keutuhan inventaris data awal (Sprint 0):
   ```bash
   npm run verify:inventory
   ```
6. Verifikasi hasil migrasi 74 listing dan aturan skema (Sprint 2):
   ```bash
   npm run verify:migration
   ```
7. Audit otomatis seluruh halaman hasil build, tautan internal, SEO, dan sitemap (Sprint 7):
   ```bash
   npm run audit:site
   ```

## Deployment ke GitHub Pages (Gratis)

Workflow otomatis sudah disiapkan di `.github/workflows/deploy.yml` menggunakan `withastro/action@v6` dan `actions/deploy-pages@v4` tanpa memerlukan secret atau API key apa pun.

Agar deployment aktif di GitHub:
1. Buka repositori di GitHub, masuk ke **Settings > Pages**.
2. Pada bagian **Build and deployment > Source**, pilih **GitHub Actions**.
3. Setiap push ke branch `main` (atau pemicu manual lewat tab **Actions**) akan membangun situs dan mempublikasikannya ke `https://syuhadaThemySabri.github.io/jajaninbandung/`.

Jika suatu saat nama repositori diganti mengikuti nama publik baru, cukup perbarui properti `base` di `astro.config.mjs` dan `siteTitle` di `src/data/site.ts`.

## Daftar Dependensi dan Alasan Penggunaan

Seluruh dependensi bersifat gratis dan *open-source*:
- `astro`: generator situs statis utama yang menghasilkan HTML ringan tanpa beban JavaScript berlebih.
- `@fontsource-variable/fraunces` & `@fontsource-variable/plus-jakarta-sans`: paket font lokal berlisensi OFL untuk tajuk editorial dan teks isi agar keterbacaan tinggi tanpa pemanggilan CDN eksternal.
- `@astrojs/check` & `typescript`: pemeriksaan tipe statis saat proses build agar kesalahan konfigurasi maupun skema data tertangkap sebelum deploy.

## Struktur Proyek

- `astro.config.mjs`: konfigurasi situs statis Astro dan `base: '/jajaninbandung'`.
- `.github/workflows/deploy.yml`: pipeline build dan deploy otomatis ke GitHub Pages.
- `public/`: aset statis publik (`favicon.svg`, `robots.txt`, `.nojekyll`, folder `images/`).
- `src/components/`: komponen sistem desain reusable (`SiteHeader.astro`, `SiteFooter.astro`, `TagBadge.astro`, `LocationMeta.astro`, `VerdictStrip.astro`, `PlaceCard.astro`, `CategoryCard.astro`, `SearchFilterBar.astro`, `StateNotice.astro`).
- `src/layouts/`: kerangka dokumen HTML semantik (`BaseLayout.astro`).
- `src/pages/`: halaman situs (`index.astro`, `direktori.astro`, `cerita/index.astro`, `cerita/[slug].astro`, `kategori/[id].astro` untuk 9 halaman kategori, `tempat/[slug].astro` untuk detail listing `published`, `tentang.astro`, `sitemap.xml.ts`, `komponen.astro` sebagai katalog komponen Sprint 3 berstatus `noindex`, dan `404.astro`).
- `src/data/`: konfigurasi identitas situs (`site.ts`), 9 kategori utama (`categories.ts`), daftar tag (`tags.ts`), skema Zod (`schemas.ts`), dan pemeriksa integritas koleksi (`validatePlaces.ts`).
- `src/content/`: koleksi konten Astro berisi 74 file listing hasil migrasi Sprint 2 di `places/` (seluruhnya berstatus `needs_review` sampai lokasi diverifikasi) serta 5 artikel cerita panjang di `stories/`.
- `src/styles/`: token warna terang/gelap terverifikasi WCAG AA/AAA dan aturan CSS dasar (`global.css`).
- `dokumentasi/`: folder khusus per tempat (`dokumentasi/<slug>/foto/` dan `dokumentasi/<slug>/review.md`) yang otomatis dibuat saat tempat baru ditambahkan (lewat `npm run watch:folders`, `npm run sync:excel`, `npm run sync:folders`, `npm run dev`, atau `npm run build`).
- `data/`: sumber mentah `KULINERIKUY.txt` (72 entri), inventaris hasil audit Sprint 0 (74 entri), dan workbook Excel `kuliner_bandung_maps_crosscheck.xlsx` untuk cross-check serta pengisian manual tautan Google Maps.
- `docs/`: rencana proyek aktif beserta addendum (`PROJECT_PLAN.md`), arah desain (`DESIGN.md`), audit data (`DATA_AUDIT.md`), dan pertanyaan terbuka (`OPEN_QUESTIONS.md`).
