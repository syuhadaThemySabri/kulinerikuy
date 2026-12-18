# HANDOFF

## 1. Project Context
Direktori kuliner personal Bandung Raya. Astro + GitHub Pages, statis, gratis, mobile-first. Root `D:\Project\Kuliner`. Rencana di `docs/PROJECT_PLAN.md` (termasuk addendum 2026-12-18).

## 2. Current Status
Sprint 0 selesai sepenuhnya (74 entri terverifikasi, semua keputusan awal tercatat, di-commit dan di-push ke `origin/main`). Sprint 1 belum dimulai, menunggu persetujuan pemilik proyek untuk lanjut.

## 3. Verified Findings
- `data/inventory.json` dan `data/inventory.csv`: 74 entri (72 dari `data/source/KULINERIKUY.txt` + 2 tambahan pemilik: Bakmi Aseu, Mie Baso Pangsit Miskam). Verifikasi: `python scripts/sprint0_verify_inventory.py` (OK).
- Semua 5 tempat berulasan panjang tercatat sebagai `longReview: text_pending`.
- 70 entri memiliki usulan `proposedArea` untuk dikoreksi pemilik; 4 entri belum punya area usulan (2 bolen + 2 tambahan).
- `mapsUrl` disiapkan kosong untuk diisi sendiri oleh pemilik proyek; skema Sprint 2 perlu mendukung multi-cabang/banyak tautan peta (D-014).
- Keputusan lengkap: `.opencode/context/DECISIONS.md` D-001 sampai D-016.

## 4. Work in Progress
Tidak ada. Sprint 0 tuntas.

## 5. Pending Work
- HIGH: persetujuan pemilik untuk memulai Sprint 1 (fondasi Astro + GitHub Pages).
- MEDIUM: Sprint 1: periksa dokumentasi deploy Astro ke GitHub Pages terbaru, ajukan ringkasan rencana perubahan sebelum membuat scaffold, siapkan Astro, GitHub Actions, base path `/kulinerikuy/`, dan perbarui `README.md`.
- MEDIUM: Sprint 2: rancang skema konten dengan dukungan multi-cabang `mapsUrl` (D-014), migrasi 74 entri, dan validasi build.
- MEDIUM: sebelum Sprint 3, sepakati arah desain dan 3 dial di `docs/DESIGN.md` bersama pemilik proyek.
- LOW (dipasok pemilik bertahap): ejaan/lokasi 2 entri tambahan, koreksi `proposedArea`, pengisian `mapsUrl`, teks 5 ulasan panjang, catatan personal, nama asli Lomie Telkom, nama publik, keputusan Sumedang.

## 6. Constraints dan asumsi
- Jangan mengarang alamat, koordinat, jam buka, harga, rating, foto, ulasan, wilayah, atau tautan peta.
- Jangan push atau deploy tanpa izin pemilik proyek.
- Antislop mode DURING aktif: tanpa karakter em dash, tanpa CTA generik, wajib `docs/DESIGN.md` + Design Read sebelum UI, Delivery Gate mulai Sprint 3.
- Listing tanpa `mapsUrl` terverifikasi tidak boleh `published` (D-009).
- Filter lokasi hanya area populer, tanpa tanggal kunjungan (D-010, D-011).
- Jangan simpan kredensial di file konteks.

## 7. Next Action
Setelah pemilik proyek menyetujui untuk memulai Sprint 1, baca persyaratan terbaru deploy Astro ke GitHub Pages (project site dengan base path `/kulinerikuy`), lalu kirimkan ringkasan pendek rencana perubahan sebelum membuat struktur proyek Astro.
