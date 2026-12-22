# HANDOFF

## 1. Project Context
Direktori kuliner personal Bandung Raya. Astro 5 + GitHub Pages (`base: '/kulinerikuy'`), statis, gratis, mobile-first, ramah lintas usia. Root `D:\Project\Kuliner`. Rencana di `docs/PROJECT_PLAN.md`, arah desain di `docs/DESIGN.md`.

## 2. Current Status
Sprint 0 dan Sprint 1 selesai. Seluruh perubahan Sprint 1 (termasuk perbaikan typo addendum, keputusan D-017 & D-018, `docs/DESIGN.md`, fondasi Astro, workflow GitHub Actions, dan pembaruan `README.md`) sudah tervalidasi build + peramban dan di-push ke `origin/main`.

## 3. Verified Findings
- `npm run verify:inventory` -> OK (74 entri; `bolen-lilit-yogya` dan `bolen-kartika-sari` terverifikasi terpisah sebagai 2 entitas berbeda sesuai D-017).
- `npm run build` (`astro check && astro build`) -> 0 errors, 0 warnings, 0 hints; menghasilkan `dist/index.html` dan `dist/404.html` dengan seluruh path aset `/kulinerikuy/` valid.
- Uji klik dan responsivitas di peramban (`1280x800`, `768x900`, `375x812`) lulus: navigasi desktop & mobile (`Escape` menutup menu), pengalih tema terang/gelap, skip link & fokus keyboard, sasaran sentuh >= 44px, 0 overflow horizontal, dan 0 error konsol.
- Seluruh pasangan warna di `docs/DESIGN.md` dan `src/styles/global.css` lulus `contrast-check.py` (teks utama >14:1 AAA, teks sekunder >7.4:1 AAA, tombol terakota >=5.61:1 AA, batas kontrol interaktif >=4.33:1).

## 4. Work in Progress
Tidak ada. Sprint 1 tuntas.

## 5. Pending Work
- HIGH: persetujuan pemilik atas hasil Sprint 1 dan `docs/DESIGN.md` untuk lanjut ke Sprint 2.
- HIGH (di sisi GitHub pemilik): pastikan **Settings > Pages > Build and deployment > Source** di repositori GitHub dipilih ke **GitHub Actions** agar workflow `.github/workflows/deploy.yml` dapat mempublikasikan build ke URL Pages.
- MEDIUM (Sprint 2): finalisasi skema koleksi konten Astro (`src/content.config.ts`) dengan dukungan multi-cabang `mapsUrl` (D-014) dan pemisahan tegas dua entitas Bolen (D-017), migrasi 74 entri dari `data/inventory.json` dengan status `needs_review` / `unverified`, dan validasi skema saat build.
- LOW (dipasok pemilik bertahap): detail lokasi/ejaan `Bakmi Aseu` & `Mie Baso Pangsit Miskam`, koreksi `proposedArea`, pengisian `mapsUrl`, teks 5 ulasan panjang, catatan personal, nama asli `Lomie Telkom`, nama publik, keputusan Sumedang.

## 6. Constraints dan Asumsi
- Jangan mengarang alamat, koordinat, jam buka, harga, rating, foto, ulasan, wilayah, atau tautan peta.
- Hanya listing `published` dengan `visited: true` dan `mapsUrl` terverifikasi yang boleh tampil di direktori publik (D-008, D-009).
- Pemilik menginstruksikan untuk selalu push setiap perubahan ke GitHub (`origin/main`).
- Antislop mode `DURING` aktif: tanpa karakter em dash, wajib mengacu ke `docs/DESIGN.md` (`ENERGY 2 / RHYTHM 2 / MOTION 1`), dan wajib menjalankan Delivery Gate pada setiap deliverable UI.

## 7. Next Action
Tunggu konfirmasi pemilik proyek untuk memulai Sprint 2 (skema data Astro Content Layer dengan dukungan multi-cabang `mapsUrl` dan migrasi 74 entri inventaris).
