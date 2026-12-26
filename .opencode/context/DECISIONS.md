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

## D-007 (2026-12-18): Klasifikasi 14 entri dikonfirmasi pemilik
Keputusan: Cuanki Ohang, Mie Baso Bintang Avon, Mie Baso Akung, Mie Baso Urat Oboy, Baso Kang Mus: `mie-miean`. Terve Chocolate, Taiyaki/Bungeoppang, Sekoteng Bangkok: `jajanan-cemilan`. Reds Dipo Seafood, Sambal Mangga Cak Kohar, Warung Perkedel Ibu Kokom, D'Okeh: `nasi-teman`. Roti Bumbu Bakar Cari Rasa: `roti-kue-pastry`. Kineruku: `kopi-teh`. Menutup D-003. Status: final. Catatan: pemilik menyebut menu Sambal Mangga sebagai "pecel ayam sambal mangga", disimpan di `foodTypes`.

## D-008 (2026-12-18): Semua entri visited true
Keputusan: pemilik proyek mengonfirmasi semua 72 tempat sudah dicoba. `visited: true` untuk semua. `contentStatus` tetap `needs_review`. Status: final.

## D-009 (2026-12-18): Tautan Google Maps wajib per listing
Keputusan: listing publik wajib punya `mapsUrl` yang sudah diperiksa. Mengubah rencana bagian 5.1 (sebelumnya opsional). Konsekuensi: listing tanpa tautan terverifikasi tidak boleh `published`. Tautan tidak boleh dibuat dari tebakan atau scraping. Cara pengisian masih pertanyaan terbuka. Dicatat sebagai addendum di `docs/PROJECT_PLAN.md`. Status: final, mekanisme pengisian terbuka.

## D-010 (2026-12-18): Navigasi area populer saja
Keputusan: filter area memakai area populer. Tanpa filter kecamatan. Status: final. Nilai `area` belum terisi.

## D-011 (2026-12-18): Keputusan kecil lain
- Tanggal kunjungan tidak ditampilkan untuk sekarang.
- Catatan personal untuk semua listing, ditulis setelah kunjungan ulang oleh pemilik.
- Wilayah administratif diverifikasi pemilik satu per satu. Menutup D-005 sebagian.
- Catatan jam buka Kopi Saring Sinar Pagi boleh tampil sebagai catatan personal dengan penanda belum diverifikasi.
- Sumedang ditunda. Nama publik tetap belum diputuskan (D-001 berlaku).

## D-012 (2026-12-18): Dua tempat berulasan panjang di luar daftar
Fakta: pemilik menyebut Bakmi Aseu dan Mie baso pangsit miskam sebagai tempat berulasan panjang. Keduanya tidak ada di sumber 72 entri. Keputusan: tidak ditambahkan dan tidak dicocokkan dengan entri lain tanpa konfirmasi. Status: menunggu pemilik.

## D-013 (2026-12-18): Penambahan 2 tempat berulasan panjang di luar daftar awal
Keputusan: menambahkan Bakmi Aseu dan Mie Baso Pangsit Miskam ke inventaris atas permintaan pemilik proyek (total inventaris menjadi 74: 72 dari `KULINERIKUY.txt` + 2 tambahan). File sumber `data/source/KULINERIKUY.txt` tetap tidak diubah. Keduanya bertanda `longReview: text_pending`, `visited: true`, `locationStatus: unverified`, dan usulan kategori `mie-miean`. Menutup D-012. Status: final (ejaan & lokasi menunggu pemilik).

## D-014 (2026-12-18): Pengisian tautan Google Maps oleh pemilik & dukungan multi-cabang
Keputusan: pemilik proyek akan mengisi sendiri tautan Google Maps untuk setiap listing. Untuk entri banyak cabang (termasuk Bolen Lilit Yogya dan Bolen Kartika Sari), pemilik akan mencantumkan beberapa cabang lewat tautan Google Maps. Konsekuensi untuk Sprint 2: skema data perlu mendukung satu atau lebih tautan cabang per listing. Status: final.

## D-015 (2026-12-18): Usulan area populer dari teks sumber
Keputusan: 70 entri diberi usulan `proposedArea` berdasarkan nama jalan/penanda di teks sumber untuk dikoreksi pemilik. Empat entri tanpa catatan lokasi tetap kosong (`Bolen Lilit Yogya`, `Bolen Kartika Sari`, `Bakmi Aseu`, `Mie Baso Pangsit Miskam`). Status: usulan, menunggu koreksi pemilik.

## D-016 (2026-12-18): Taiyaki/Bungeoppang tanpa nama dagang
Keputusan: listing tetap memakai nama produk (`Taiyaki/Bungeoppang`) karena tempat berjualan di Jl. Lengkong Kecil tersebut tidak memiliki nama dagang. Status: final.

## D-017 (2026-12-22): Bolen Lilit Yogya dan Bolen Kartika Sari tetap dua entitas terpisah
Keputusan: `bolen-lilit-yogya` dan `bolen-kartika-sari` adalah dua entitas usaha yang berbeda dan wajib dipertahankan sebagai dua listing terpisah di kategori `roti-kue-pastry` (tidak boleh digabung meskipun keduanya sama-sama produk bolen multi-cabang). Terverifikasi terpisah di `data/inventory.json` dan `data/inventory.csv`. Status: final.

## D-018 (2026-12-22): Arah desain, aksesibilitas lintas usia, dan mode antislop DURING
Keputusan: pemilik menetapkan karakter visual `minimalis, homey, open-minded, cheerful, trustworthy, culinary, appetizing` dengan keterbacaan tinggi dan kemudahan pemakaian untuk semua kalangan dan kelompok usia. Mode `antislop` ditetapkan `DURING` dan dituangkan ke `docs/DESIGN.md` dengan palet hangat terverifikasi WCAG AA/AAA (termasuk dukungan tema terang dan gelap) serta tiga dial `ENERGY 2 / RHYTHM 2 / MOTION 1`. Status: aktif, dapat dikalibrasi ulang pemilik sebelum Sprint 3.

## D-019 (2026-12-22): Kalibrasi gaya bahasa (Voice Calibration) dari Review panjang.txt
Keputusan: pemilik meminta penulisan teks situs mengacu pada gaya bahasa asli di `Review panjang.txt` (sudut pandang orang pertama `gue`/`lu` yang santai, akrab, jujur apa adanya, tanpa istilah formal/brosur yang kaku, namun tetap rapi dan mudah dibaca semua umur) dengan saringan `antislop-copywriting`. Aturan suara dicatat pada bagian 6 `docs/DESIGN.md` dan diterapkan ke seluruh antarmuka. Status: final.

## D-020 (2026-12-22): Skema data Sprint 2 dan migrasi 74 listing ke koleksi konten Astro
Keputusan: memigrasikan 74 entri inventaris ke `src/content/places/<id>.md` dengan validasi Zod di `src/data/schemas.ts` dan `src/content.config.ts`. Skema menggunakan array `mapsLinks` (`{ label?, url, verified }`) untuk mendukung satu maupun banyak cabang (`D-014`), menolak build jika `contentStatus: 'published'` tidak memiliki tautan `https://` terverifikasi (`D-009`) atau `visited: false`, memisahkan `locationNoteRaw` dari `addressText` terverifikasi, mencatat lokasi pemilik dari `Review panjang.txt` pada `bakmi-aseu` serta `mie-baso-pangsit-miskam`, dan mengarsipkan salinan utuh `data/source/REVIEW_PANJANG.txt`. Status: final.

## D-021 (2026-12-22): Persetujuan gaya bahasa baru, jeda pengisian mapsLinks, dan pencantuman skor/harga pribadi di cerita Sprint 6
Keputusan:
1. Pemilik menyetujui gaya bahasa percakapan hasil kalibrasi `Review panjang.txt` (`D-019`) dan menginstruksikan lanjut ke Sprint 3.
2. Pengisian `mapsLinks` oleh pemilik boleh ditahan sementara selama pembangunan Sprint 3-7 dan baru wajib terisi pada listing yang hendak diubah menjadi `contentStatus: 'published'`.
3. Untuk halaman cerita/ulasan panjang di Sprint 6 nanti, catatan kisaran harga dan skor kuantitatif pribadi (`x/5`) yang ditulis pemilik di `Review panjang.txt` tetap dimuat utuh di dalam artikel sebagai opini pribadi pendamping penjelasan kualitatif (bukan sebagai widget rating bintang pada seluruh kartu direktori). Status: final.


## D-022 (2026-12-22): Penilaian pribadi (Rating Overall & Dateng Lagi / Repeat Order) pada listing dan cerita
Keputusan: atas permintaan pemilik proyek (mengacu gaya ringkasan penilaian seperti Female Daily), setiap listing (`places`) dan cerita (`stories`) mendukung dua field opsional: `personalRating` (`1` sampai `5`) dan `wouldRevisit` (`boolean`: `Ya, mau balik lagi` / `Tidak, cukup sekali`). Ditampilkan lewat komponen `VerdictStrip.astro` di bagian bawah `PlaceCard`, halaman detail tempat, dan halaman cerita, **hanya jika nilainya benar-benar diisi pemilik** (tidak pernah mengarang skor atau keputusan dateng lagi). Status: final.


## D-023 (2026-12-23): Titik Google Maps sebagai acuan tunggal lokasi publik (menggantikan catatan awal .txt yang usang)
Keputusan: untuk seluruh listing `published`, alamat dan area yang tampil ke publik (`addressText`, `area`, `cityOrRegency`) diambil sepenuhnya dari titik Google Maps yang diisi pemilik, **bukan** dari catatan lama di `KULINERIKUY.txt` (karena sebagian cabang di catatan lama sudah tutup atau tidak relevan, mis. Batagor H. Isan di Tubagus Ismail). Untuk usaha multi-cabang, link Google Maps yang tercantum adalah cabang spesifik yang pernah didatangi langsung oleh pemilik. Catatan mentah `locationNoteRaw` tetap disimpan di frontmatter sebagai jejak audit historis, tetapi tidak ditampilkan maupun diindeks pencarian saat `addressText` terverifikasi tersedia. Status: final.


## D-024 (2026-12-26): Penghapusan 3 listing dan penayangan 3 listing tersisa memakai patokan lokasi awal
Keputusan pemilik proyek terhadap 6 entri yang belum memiliki tautan Google Maps:
1. **Dihapus dari daftar aktif (`src/content/places/`)**: `d-okeh` (cabang terlalu banyak seperti KFC), `reds-dipo-seafood` (sudah tutup permanen), dan `taiyaki-bungeoppang` (sulit dicari di Maps & patokan terlupa). Arsip sumber asli `data/source/KULINERIKUY.txt` tetap utuh tidak diubah.
2. **Ditayangkan memakai patokan lokasi dari catatan awal** (`allowPublishWithoutMaps: true`, `locationStatus: "unverified"`, `mapsLinks: []`): `lomie-telkom` (Gasibu), `mie-baso-pangsit-miskam` (Lengkong & Burangrang), dan `baso-tahu-pak-ade` (`Baso Tahu Abah`, Cihapit & Riau). Skema `placeSchema` diberi pengecualian eksplisit `allowPublishWithoutMaps` agar pagar `D-009` tetap menjaga entri lain sekaligus menampilkan penanda jujur *"Patokan dari catatan awal (titik peta belum dicek)"* pada ketiga entri tersebut. Total listing aktif menjadi **71 tempat (seluruhnya `published`)**. Status: final.


## D-025 (2026-12-26): Nama publik resmi "Jajanin Bandung"
Keputusan: pemilik menetapkan nama publik resmi situs sebagai **Jajanin Bandung** (menutup `D-001`). Diterapkan di `src/data/site.ts` (`siteTitle: 'Jajanin Bandung'`, `isTemporaryTitle: false`), `package.json`, dan `public/favicon.svg` (inisial `J`). Base path GitHub Pages tetap `/kulinerikuy` selama nama repositori belum diubah. Status: final.

## D-026 (2026-12-26): Palet warna Hero Teal + Pastel serasi untuk Mode Siang dan Mode Malam
Keputusan: atas arahan pemilik proyek, palet warna situs diperbarui dari terakota-krem menjadi **Hero Teal (`#0D7377`)** dengan pasangan warna **pastel seafoam (`#F4FAF9`, `#E4F2F0`, `#D6EFEA`)** dan **pastel peach (`#FDECE4` / `#9A3412`)** untuk Mode Siang, serta **Deep Ocean Teal (`#0F1D1E`, `#16292B`, `#1B3133`)** dengan **Pastel Aqua (`#5DD3CF`, `#8BE8DC`)** dan **Pastel Peach (`#F9B99F`)** untuk Mode Malam. Seluruh 23 pasangan warna teks, tombol, lencana, dan batas interaktif telah diverifikasi lulus WCAG AA/AAA (teks utama > 12:1, tombol utama 5.62:1 siang / 9.56:1 malam, batas interaktif > 4.4:1). Status: final.
