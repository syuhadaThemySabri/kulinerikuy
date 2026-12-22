# Pertanyaan Terbuka

Diperbarui: 2026-12-22, setelah kalibrasi gaya bahasa `Review panjang.txt` dan penyelesaian Sprint 2. Keputusan dicatat di `.opencode/context/DECISIONS.md`.

## Sudah dijawab

| Topik | Jawaban |
|---|---|
| Kunjungan | Semua entri sudah dicoba (`visited: true` untuk seluruh 74 entri). |
| Tambahan 2 tempat ulasan panjang | Bakmi Aseu dan Mie Baso Pangsit Miskam ditambahkan ke inventaris (total 74 entri; file sumber `KULINERIKUY.txt` tetap utuh). Catatan lokasi dari `Review panjang.txt` sudah masuk ke hasil migrasi Sprint 2 (`Gg. Siti, Karanganyar, Astanaanyar` dan `Jalan Talaga Bodas, Burangrang`). |
| Teks lima ulasan panjang | Sudah tersedia di `Review panjang.txt` dan diarsipkan utuh ke `data/source/REVIEW_PANJANG.txt` (5 tempat bertanda `longReviewStatus: available_unformatted` di `src/content/places/`). Pemformatan artikel ke `src/content/stories/` dijadwalkan pada Sprint 6. |
| Gaya bahasa & tampilan | Tampilan awal disetujui pemilik; gaya penulisan dikalibrasi mengikuti suara percakapan santai di `Review panjang.txt` (`D-019`) dan telah dikonfirmasi cocok oleh pemilik (`D-021`). |
| Waktu pengisian `mapsLinks` | Boleh di-hold selama pembangunan Sprint 3 s.d. Sprint 7; baru wajib diisi pada listing yang ingin diubah ke `contentStatus: published` (`D-021`). |
| Harga & skor pribadi di cerita panjang | Kisaran harga dan skor pribadi (`x/5`) di `Review panjang.txt` tetap ditulis utuh sebagai opini pribadi di dalam artikel cerita Sprint 6 pendamping penjelasan kualitatif (`D-021`). |
| Klasifikasi ambigu | Cuanki Ohang: Mie-Miean. Terve Chocolate: Jajanan & Camilan. Reds Dipo Seafood: Nasi dan Temen-temennya. Sambal Mangga Cak Kohar: Nasi dan Temen-temennya (menu: pecel ayam sambal mangga). Warung Perkedel Ibu Kokom: Nasi dan Temen-temennya. Taiyaki/Bungeoppang: Jajanan & Camilan. D'Okeh: Nasi dan Temen-temennya. |
| Usulan sedang | Tiga Mie Baso (Bintang Avon, Akung, Urat Oboy) tetap Mie-Miean. Baso Kang Mus tidak dipindah, tetap Mie-Miean. Roti Bumbu Bakar Cari Rasa, Kineruku, dan Sekoteng Bangkok tetap di kategori usulan. |
| Tautan Google Maps | Wajib per listing, akan diisi sendiri oleh pemilik proyek (field array `mapsLinks` sudah disiapkan di `src/content/places/*.md`). |
| Usulan area populer | Diizinkan diusulkan dari teks sumber untuk dikoreksi pemilik. Sudah terisi pada `proposedArea` untuk 72 dari 74 entri di `src/content/places/` (tinggal 2 entri multi-cabang Bolen yang belum punya patokan satu area). |
| Bolen Lilit Yogya & Bolen Kartika Sari | Dua entitas usaha berbeda dan wajib tetap menjadi 2 listing terpisah di kategori `roti-kue-pastry` (`D-017`). Masing-masing banyak cabang; pemilik akan mencantumkan beberapa cabang melalui `mapsLinks` nanti (`D-014`). |
| Taiyaki/Bungeoppang | Tidak punya nama dagang, memakai nama produk, berjualan di Jl. Lengkong Kecil. |
| Wilayah | Diverifikasi satu per satu oleh pemilik proyek. |
| Kopi Saring Sinar Pagi | Catatan buka pagi boleh tampil sebagai catatan personal dengan penanda belum diverifikasi. |
| Tanggal kunjungan | Tidak ditampilkan untuk sekarang. |
| Catatan personal | Niatnya untuk semua listing, ditulis setelah kunjungan ulang oleh pemilik. |
| Navigasi | Area populer saja, tanpa filter kecamatan. |
| Sumedang | Ditunda. |
| Nama publik | Belum diputuskan. Tetap `Bandung Food Guide` sementara. |
| Lomie Telkom | Nama asli belum diketahui, akan dicari pemilik proyek. |

## Masih terbuka (tidak memblokir Sprint 4)

1. **Konfirmasi ejaan & kategori 2 entri tambahan (`bakmi-aseu` & `mie-baso-pangsit-miskam`):** konfirmasi kapitalisasi resmi nama usaha dan konfirmasi kategori `mie-miean`.
2. **Koreksi usulan `proposedArea` populer:** tinjau `proposedArea` pada 72 listing di `src/content/places/` (termasuk `Astana Anyar` untuk Bakmi Aseu, `Talaga Bodas` untuk Miskam, singkatan DU -> Dipatiukur, dan pengelompokan Dago) sebelum dipindahkan ke field `area` terverifikasi.
3. **Pengisian `mapsLinks` dan multi-cabang (bertahap sebelum `published`):** pemilik proyek akan mencicil tautan Google Maps (`https://...`) pada `src/content/places/*.md` saat siap menayangkan listing ke publik, termasuk daftar cabang untuk 7 entri multi-cabang (`batagor-h-isan`, `batagor-kahuripan`, `d-okeh`, `kopi-toko-djawa`, `kozi-coffee`, `bolen-lilit-yogya`, `bolen-kartika-sari`).
4. **Nama publik, nama asli `Lomie Telkom`, & cakupan Sumedang:** diselesaikan sebelum peluncuran (Sprint 8).
