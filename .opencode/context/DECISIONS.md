# DECISIONS

## D-001 (2026-12-18): Nama publik
Keputusan: nama publik belum diputuskan, pakai `Bandung Food Guide` sementara dari satu berkas konfigurasi. Sumber: rencana bagian 3.2. Status: baseline dari rencana.

## D-002 (2026-12-18): Sembilan kategori utama
Keputusan: taksonomi 9 kategori dari rencana dipakai apa adanya. Honorable Mention bukan kategori. Status: baseline dari rencana.

## D-003 (2026-12-18): Entri ambigu tidak diputuskan sepihak
Keputusan: Terve Chocolate dan Reds Dipo Seafood diberi status `needs_decision` tanpa usulan kategori. Entri lain yang ambigu diberi usulan dengan keyakinan rendah atau sedang. Alasan: rencana melarang menebak dan melarang kategori baru. Alternatif: menaruh Reds Dipo Seafood di nasi-teman. Ditolak karena itu tebakan. Status: menunggu pemilik proyek.

## D-004 (2026-12-18): Entri multi-cabang tidak dipecah
Keputusan: satu entri tetap satu baris di inventaris dengan catatan cabang di `flags`. Alasan: rencana bagian 5 (Sprint 2 butir 12). Status: menunggu pemilik proyek.

## D-005 (2026-12-18): Wilayah administratif tidak diisi
Keputusan: `regionCheck` hanya menandai entri yang perlu dicek. Tidak ada wilayah yang ditebak dari nama jalan. Status: menunggu verifikasi.

## D-006 (2026-12-18): Skrip audit di repo
Keputusan: simpan skrip pembangun dan pemeriksa inventaris di `scripts/`. Alasan: inventaris bisa dibangun ulang dan dicek terhadap sumber. Skrip tidak mengubah sumber. Ini penambahan di luar daftar deliverable rencana, dilaporkan di laporan Sprint 0.
