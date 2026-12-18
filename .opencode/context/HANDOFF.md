# HANDOFF

## 1. Project Context
Direktori kuliner personal Bandung Raya. Astro + GitHub Pages, statis, gratis, mobile-first. Root `D:\Project\Kuliner`. Rencana di `docs/PROJECT_PLAN.md`.

## 2. Current Status
Sprint 0 selesai dikerjakan dan diverifikasi. Menunggu persetujuan pemilik proyek. Sprint 1 belum dimulai.

## 3. Verified Findings
- 72 entri di `data/source/KULINERIKUY.txt`, semuanya ada di `data/inventory.json` (cek: `python scripts/sprint0_verify_inventory.py`).
- Usulan kategori dan 14 entri yang perlu ditinjau: `docs/DATA_AUDIT.md` bagian 2 dan 3.
- Catatan lokasi, cabang, dan nama belum pasti: `docs/DATA_AUDIT.md` bagian 4.

## 4. Work in Progress
Tidak ada. Semua deliverable Sprint 0 selesai.

## 5. Pending Work
- HIGH: persetujuan Sprint 0 dan jawaban `docs/OPEN_QUESTIONS.md` bagian B dan butir 4.
- HIGH: lima ulasan panjang, nama dan teks dari pemilik proyek.
- MEDIUM: Sprint 1 (Astro, GitHub Actions, base path Pages, README). Periksa dokumentasi GitHub Pages dan Astro terbaru dulu.
- MEDIUM: arah desain `docs/DESIGN.md` bersama pemilik proyek sebelum Sprint 3.
- LOW: commit lokal hasil Sprint 0 bila diizinkan.

## 6. Constraints dan asumsi
- Jangan mengarang alamat, koordinat, jam buka, harga, rating, foto, ulasan, wilayah.
- Jangan push atau deploy tanpa izin. Jangan ubah nama publik, cakupan, taksonomi.
- Antislop mode DURING: tanpa em dash, tanpa CTA generik, delivery gate mulai Sprint 3.
- Asumsi belum terkonfirmasi: apakah semua 72 entri sudah dicoba (`visited: unconfirmed`).
- Jangan simpan kredensial di file konteks.

## 7. Next Action
Setelah pemilik proyek menyetujui Sprint 0, mulai Sprint 1: baca dokumentasi deploy Astro ke GitHub Pages yang terbaru, lalu usulkan ringkasan rencana perubahan sebelum membuat scaffold.
