# PROJECT_STATE

Terakhir diperbarui: 2026-12-18

## Identitas
- Proyek: direktori kuliner personal Bandung Raya (nama publik belum diputuskan, nama sementara `Bandung Food Guide`).
- Root: `D:\Project\Kuliner`
- Repo: branch `main`, remote `origin` = https://github.com/syuhadaThemySabri/kulinerikuy.git. Belum ada commit dan belum ada push.
- Rencana utama: `PROJECT_PLAN_DIREKTORI_KULINER_BANDUNG_RAYA.md` (salinan di `docs/PROJECT_PLAN.md`).

## Stack
- Target: Astro + GitHub Pages, statis, gratis. Belum dipasang (mulai Sprint 1). Terverifikasi di mesin: Python 3.15.0, Node v24.22.0.

## Fase
- Sprint 0: selesai dikerjakan, menunggu persetujuan pemilik proyek.
- Sprint 1 dan seterusnya: belum dimulai. Jangan mulai sebelum ada persetujuan.

## Struktur saat ini
- `data/source/KULINERIKUY.txt`: sumber mentah (identik dengan root, hash cocok).
- `data/inventory.json`, `data/inventory.csv`: inventaris 72 entri.
- `docs/PROJECT_PLAN.md`, `docs/DATA_AUDIT.md`, `docs/OPEN_QUESTIONS.md`.
- `scripts/sprint0_build_inventory.py`, `scripts/sprint0_verify_inventory.py`.
- `.opencode/context/`: checkpoint ini.

## Fakta terverifikasi
- 72 entri bernomor di sumber, 9 bagian. Verifikasi lewat `python scripts/sprint0_verify_inventory.py` (hasil OK).
- Usulan kategori: mie-miean 21, bakso-baso-tahu 7, sate-satean 3, soto-sop 4, nasi-teman 6, jajanan-cemilan 2, western-mancanegara 2, roti-kue-pastry 9, kopi-teh 16, butuh keputusan 2 (Terve Chocolate, Reds Dipo Seafood).
- Semua entri: visited `unconfirmed`, locationStatus `unverified`, contentStatus `needs_review`.

## Isu dan pertanyaan terbuka
- Lihat `docs/OPEN_QUESTIONS.md` (15 butir). Yang paling memblokir Sprint 2: klasifikasi entri ambigu dan konfirmasi `visited`.
- Lima ulasan panjang: nama dan teks belum ada.

## Aturan aktif
- Tidak mengarang data. Tidak push atau deploy tanpa izin. Antislop mode DURING aktif. Tidak ada em dash di teks yang saya tulis.
