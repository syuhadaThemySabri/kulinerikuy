# PROJECT_STATE

Terakhir diperbarui: 2026-12-18

## Identitas
- Proyek: direktori kuliner personal Bandung Raya (nama publik belum diputuskan, nama sementara `Bandung Food Guide`).
- Root: `D:\Project\Kuliner`
- Repo: branch `main`, remote `origin` = https://github.com/syuhadaThemySabri/kulinerikuy.git.
- Rencana utama: `PROJECT_PLAN_DIREKTORI_KULINER_BANDUNG_RAYA.md` (salinan + addendum di `docs/PROJECT_PLAN.md`).

## Stack
- Target: Astro + GitHub Pages, statis, gratis. Belum dipasang (mulai Sprint 1). Terverifikasi di mesin: Python 3.15.0, Node v24.22.0.

## Fase
- Sprint 0: selesai, jawaban pemilik putaran 1 & 2 sudah diterapkan, di-commit dan di-push. Siap masuk Sprint 1 setelah persetujuan mulai Sprint 1.
- Sprint 1 dan seterusnya: belum dimulai.

## Struktur saat ini
- `data/source/KULINERIKUY.txt`: sumber mentah 72 entri (identik dengan root, tidak diubah).
- `data/inventory.json`, `data/inventory.csv`: inventaris 74 entri (72 sumber + 2 tambahan pemilik) dengan usulan `proposedArea` dan kolom kosong `mapsUrl`.
- `docs/PROJECT_PLAN.md`, `docs/DATA_AUDIT.md`, `docs/OPEN_QUESTIONS.md`.
- `scripts/sprint0_build_inventory.py`, `scripts/sprint0_verify_inventory.py`.
- `.opencode/context/`: checkpoint ini.

## Fakta terverifikasi
- 74 entri total: 72 cocok baris per baris dengan `data/source/KULINERIKUY.txt` + 2 tambahan pemilik (Bakmi Aseu, Mie Baso Pangsit Miskam). Verifikasi lewat `python scripts/sprint0_verify_inventory.py` (hasil OK).
- Kategori: mie-miean 24, bakso-baso-tahu 6, sate-satean 3, soto-sop 4, nasi-teman 7, jajanan-cemilan 4, western-mancanegara 2, roti-kue-pastry 8, kopi-teh 16. 14 entri `owner_confirmed`, 60 `proposed`.
- Semua 5 tempat berulasan panjang tercatat (`longReview: text_pending`): Mie 123, Bakmi Aseu, Tsukamie Noodle Bar, Mie Baso Pangsit Miskam, Mie Baso Bintang Avon.
- Semua entri: `visited: true`, `locationStatus: unverified`, `contentStatus: needs_review`, `mapsUrl: ""`.
- 70 entri memiliki `proposedArea` usulan untuk dikoreksi pemilik; 4 entri kosong (2 bolen + 2 tambahan).

## Isu dan pertanyaan terbuka
- Lihat `docs/OPEN_QUESTIONS.md` bagian Masih terbuka (6 butir; tidak memblokir Sprint 1).
- Skema Sprint 2 harus mendukung beberapa tautan cabang Google Maps untuk satu listing (D-014).

## Aturan aktif
- Tidak mengarang data. Tidak push atau deploy tanpa izin. Antislop mode DURING aktif. Tidak ada em dash di teks yang ditulis agen.
