# Pertanyaan Terbuka

Diperbarui: 2026-12-18, setelah putaran kedua jawaban pemilik proyek. Keputusan yang sudah diambil dicatat di `.opencode/context/DECISIONS.md`.

## Sudah dijawab

| Topik | Jawaban |
|---|---|
| Kunjungan | Semua entri sudah dicoba (`visited: true` untuk seluruh 74 entri). |
| Tambahan 2 tempat ulasan panjang | Bakmi Aseu dan Mie Baso Pangsit Miskam ditambahkan ke inventaris (total 74 entri; file sumber `KULINERIKUY.txt` tetap utuh). |
| Klasifikasi ambigu | Cuanki Ohang: Mie-Miean. Terve Chocolate: Jajanan & Camilan. Reds Dipo Seafood: Nasi dan Temen-temennya. Sambal Mangga Cak Kohar: Nasi dan Temen-temennya (menu: pecel ayam sambal mangga). Warung Perkedel Ibu Kokom: Nasi dan Temen-temennya. Taiyaki/Bungeoppang: Jajanan & Camilan. D'Okeh: Nasi dan Temen-temennya. |
| Usulan sedang | Tiga Mie Baso (Bintang Avon, Akung, Urat Oboy) tetap Mie-Miean. Baso Kang Mus tidak dipindah, tetap Mie-Miean. Roti Bumbu Bakar Cari Rasa, Kineruku, dan Sekoteng Bangkok tetap di kategori usulan. |
| Tautan Google Maps | Wajib per listing, akan diisi sendiri oleh pemilik proyek (kolom `mapsUrl` disiapkan kosong di inventaris). |
| Usulan area populer | Diizinkan diusulkan dari teks sumber untuk dikoreksi pemilik. Sudah diisi untuk 70 entri di `data/inventory.csv`. |
| Bolen Lilit Yogya & Bolen Kartika Sari | Banyak cabang; pemilik akan mencantumkan beberapa cabang melalui tautan Google Maps nanti. Skema Sprint 2 perlu mendukung banyak cabang/tautan peta. |
| Taiyaki/Bungeoppang | Tidak punya nama dagang, memakai nama produk, berjualan di Jl. Lengkong Kecil. |
| Wilayah | Diverifikasi satu per satu oleh pemilik proyek. |
| Kopi Saring Sinar Pagi | Catatan buka pagi boleh tampil sebagai catatan personal dengan penanda belum diverifikasi. |
| Tanggal kunjungan | Tidak ditampilkan untuk sekarang. |
| Catatan personal | Niatnya untuk semua listing, ditulis setelah kunjungan ulang oleh pemilik. |
| Navigasi | Area populer saja, tanpa filter kecamatan. |
| Sumedang | Ditunda. |
| Nama publik | Belum diputuskan. Tetap `Bandung Food Guide` sementara. |
| Lomie Telkom | Nama asli belum diketahui, akan dicari pemilik proyek. |
| Commit & push Sprint 0 | Disetujui pemilik proyek. |

## Masih terbuka (tidak memblokir Sprint 1)

1. **Detail 2 entri tambahan (Bakmi Aseu & Mie Baso Pangsit Miskam):** ejaan resmi nama, catatan lokasi/area, dan konfirmasi kategori `mie-miean`.
2. **Teks lima ulasan panjang:** untuk Mie 123, Bakmi Aseu, Tsukamie Noodle Bar, Mie Baso Pangsit Miskam, dan Mie Baso Bintang Avon (semua berstatus `longReview: text_pending`).
3. **Koreksi usulan `area` populer:** tinjau kolom `proposedArea` dan `areaNote` di `data/inventory.csv`, terutama singkatan DU -> Dipatiukur dan pengelompokan Dago.
4. **Pengisian `mapsUrl` dan multi-cabang:** pemilik proyek akan mengisi tautan Google Maps untuk setiap listing, termasuk daftar cabang untuk entri multi-cabang (Batagor H. Isan, Batagor Kahuripan, D'Okeh, Kopi Toko Djawa, Kozi Coffee, Bolen Lilit Yogya, Bolen Kartika Sari).
5. **Arah desain (`docs/DESIGN.md`):** dibahas bersama sebelum Sprint 3, termasuk penetapan tiga dial (`ENERGY`, `RHYTHM`, `MOTION`).
6. **Nama publik & Sumedang:** belum mendesak; diselesaikan sebelum peluncuran (Sprint 8).
