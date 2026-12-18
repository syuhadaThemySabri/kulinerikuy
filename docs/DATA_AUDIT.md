# Audit Data Sprint 0

Tanggal audit: 2026-12-18
Sumber: `data/source/KULINERIKUY.txt` (salinan byte-identik dari `KULINERIKUY.txt`, hash SHA-256 `F1979E09E2C2F6BE54A42938FBA19CB8252DDFA7D2F60B1CF3F7BC701315979A`)
Inventaris: `data/inventory.json` dan `data/inventory.csv`

Pembaruan 2026-12-18 (sesi 2): pemilik proyek menyetujui penambahan 2 tempat berulasan panjang di luar `KULINERIKUY.txt` (Bakmi Aseu dan Mie Baso Pangsit Miskam) sehingga total inventaris menjadi 74 entri. Usulan nilai `area` populer juga ditambahkan untuk 70 entri berdasarkan teks sumber, dan kolom `mapsUrl` disiapkan kosong untuk diisi pemilik proyek. Jawaban lengkap ada di `docs/OPEN_QUESTIONS.md`.

## 1. Jumlah entri

Terhitung 72 entri bernomor di sumber `KULINERIKUY.txt`, ditambah 2 entri tambahan atas permintaan pemilik proyek (Bakmi Aseu dan Mie Baso Pangsit Miskam), sehingga total inventaris menjadi **74 entri**. Pemeriksaan `scripts/sprint0_verify_inventory.py` memastikan setiap baris sumber ada tepat satu kali di inventaris, tanpa mengubah file sumber mentah.

| Bagian di sumber | Jumlah |
|---|---|
| Soal Mie dan Baso | 22 |
| Baso tahu dan Batagor | 6 |
| Sate-Satean | 3 |
| Soto dan Sop | 4 |
| Ayam, Bebek, Pecel, dan kawan-kawan | 5 |
| Western | 2 |
| Bakery, Pastry, and Dessert | 9 |
| Kopi dan Teh | 16 |
| Honorable Mention (nyampur-nyampur) | 5 |
| Tambahan pemilik proyek (di luar sumber) | 2 |
| Total | 74 |

## 2. Usulan kategori

| ID kategori | Nama | Jumlah usulan |
|---|---|---|
| `mie-miean` | Mie-Miean | 24 |
| `bakso-baso-tahu` | Bakso, Baso Tahu & Kawan-Kawan | 6 |
| `sate-satean` | Sate-Satean | 3 |
| `soto-sop` | Soto, Sop, dan Kolega | 4 |
| `nasi-teman` | Nasi dan Temen-temennya | 7 |
| `jajanan-cemilan` | Jajanan & Camilan | 4 |
| `western-mancanegara` | Western & Mancanegara | 2 |
| `roti-kue-pastry` | Roti, Kue, dan Pastry | 8 |
| `kopi-teh` | Kopi dan Teh | 16 |
| Total | | 74 |

Tidak ada entri yang tersisa tanpa kategori.

Dasar usulan: bagian asal di sumber, kecuali entri yang tercantum di bagian 3. Honorable Mention tidak dipakai sebagai kategori. Kelima entrinya dipetakan satu per satu.

Status klasifikasi: 14 `owner_confirmed`, 60 `proposed` dengan keyakinan tinggi (58 mengikuti bagian asal di sumber, 2 tambahan baru di `mie-miean`).

## 3. Entri yang dikonfirmasi pemilik proyek

| Entri | Kategori final |
|---|---|
| Cuanki Ohang | `mie-miean` |
| Terve Chocolate | `jajanan-cemilan` |
| Reds Dipo Seafood | `nasi-teman` |
| Sambal Mangga Cak Kohar | `nasi-teman` (menu dari pemilik: pecel ayam sambal mangga) |
| Warung Perkedel Ibu Kokom | `nasi-teman` |
| Taiyaki/Bungeoppang | `jajanan-cemilan` |
| D'Okeh | `nasi-teman` |
| Mie Baso Bintang Avon, Mie Baso Akung, Mie Baso Urat Oboy | `mie-miean` |
| Baso Kang Mus | `mie-miean` (pemilik menolak pemindahan ke Bakso) |
| Roti Bumbu Bakar Cari Rasa | `roti-kue-pastry` |
| Kineruku | `kopi-teh` |
| Sekoteng Bangkok | `jajanan-cemilan` |

Catatan: Reds Dipo Seafood dan Sambal Mangga Cak Kohar sebelumnya tanpa usulan atau berkeyakinan rendah. Sekarang keduanya final berdasarkan jawaban pemilik.

## 4. Catatan lokasi dan data yang belum pasti

Semua 74 entri berstatus lokasi `unverified`. Teks lokasi asli disimpan apa adanya di `locationNoteRaw` (termasuk ejaan seperti "Jl. DIpatiukur").

- **Tanpa catatan lokasi:** Bolen Lilit Yogya, Bolen Kartika Sari (keduanya banyak cabang; pemilik akan mencantumkan beberapa cabang lewat tautan Google Maps nanti), serta 2 entri tambahan baru (Bakmi Aseu, Mie Baso Pangsit Miskam).
- **Nama belum pasti / tanpa nama dagang:** Lomie Telkom (sumber menulis "gatau nama benernya apa", pemilik akan mencari tahu) dan Taiyaki/Bungeoppang (dikonfirmasi pemilik tidak memiliki nama dagang, hanya memakai nama produk dan berjualan di Jl. Lengkong Kecil).
- **Usulan area populer:** 70 entri sudah diberi usulan `proposedArea` dari teks sumber untuk dikoreksi pemilik. Empat entri belum memiliki usulan area (Bolen Lilit Yogya, Bolen Kartika Sari, Bakmi Aseu, Mie Baso Pangsit Miskam). Tujuh entri diberi `areaNote` karena memuat tafsiran singkatan atau pengelompokan (misalnya DU menjadi Dipatiukur, Bukit Dago Selatan menjadi Dago).
- **Banyak cabang:** Batagor H. Isan, Batagor Kahuripan, D'Okeh (dua cabang: Jl. Sariwangi dan Jl. Cihanjuang), Kopi Toko Djawa, Kozi Coffee. Entri tidak dipecah per cabang karena rencana melarang memecah tanpa persetujuan.
- **Lokasi bukan satu nama jalan:** Mie Ayam Tulus (Kopo Permai), Waroeng Snoepen (nama kompleks), Batagor Sanjaya Rasa (persimpangan), Lomie Imam Bonjol (pujasera), BBQ Mountain Boys Burger (komplek ruko).
- **Keterangan jam dari sumber:** Kopi Saring Sinar Pagi disebut buka pagi sampai agak siang. Ini catatan pemilik, belum diverifikasi, dan tidak boleh tampil sebagai jam buka.
- **Referensi silang:** Pabrik Kopi Dartoyo disebut bersebelahan dengan Mie Baso Bintang Avon.
- **Wilayah administratif belum dipetakan:** sumber hanya memberi nama jalan atau kawasan. Wilayah (kota atau kabupaten) tidak ditebak. Entri berikut ditandai `regionCheck` karena nama jalan atau kawasannya patut dicek terhadap empat wilayah cakupan awal: Batagor Abrag Stone, D'Okeh, Mie Ayam Tulus, Warung Perkedel Ibu Kokom, BBQ Mountain Boys Burger, Soto Ahri, Fugol Coffee Roasters. Tanda ini bukan klaim bahwa entri tersebut di luar cakupan.
- **Sumedang:** tidak ada entri yang secara eksplisit menyebut Sumedang di sumber. Keputusan cakupan Sumedang tetap terbuka.

## 5. Status kunjungan, lokasi, dan konten

- `visited`: `true` untuk semua 74 entri, atas konfirmasi pemilik proyek pada 2026-12-18.
- `locationStatus`: `unverified` untuk semua entri. Pemilik proyek akan memverifikasi satu per satu.
- `contentStatus`: `needs_review` untuk semua entri. Tidak ada entri yang siap tampil publik.
- Tautan Google Maps: pemilik proyek mewajibkan setiap listing punya tautan dan akan mengisinya sendiri. Kolom `mapsUrl` disiapkan kosong di inventaris dan tidak ada tautan yang dibuat dari tebakan.

## 6. Lima ulasan panjang

Pemilik proyek menyebut lima tempat: Mie 123, Bakmi Aseu, Tsukamie Noodle Bar, Mie Baso Pangsit Miskam, dan Mie Baso Bintang Avon.

- Kelimanya sudah tercatat di inventaris dengan `longReview: text_pending` (Bakmi Aseu dan Mie Baso Pangsit Miskam ditambahkan atas permintaan pemilik di luar `KULINERIKUY.txt`).
- Teks kelima ulasan belum diterima dan tidak ada yang dibuat.

## 7. Informasi yang masih kurang

Untuk semua entri: tautan Google Maps yang sudah diperiksa (wajib), alamat lengkap, wilayah administratif, nilai `area` populer, dan catatan personal (butuh kunjungan ulang). Foto hanya bila pemilik proyek ingin menampilkannya. Tanggal kunjungan tidak ditampilkan untuk sekarang. Alamat, koordinat, jam buka, harga, nomor telepon, dan rating sengaja tidak diisi.

## 8. Usulan struktur repositori dan data

Mengikuti struktur di rencana (bagian Sprint 1), dengan penyesuaian kecil yang menunggu persetujuan:

```text
/
├── data/
│   ├── source/KULINERIKUY.txt    sumber mentah, tidak diubah
│   ├── inventory.json            inventaris Sprint 0
│   └── inventory.csv             tampilan tabel untuk ditinjau di spreadsheet
├── docs/
│   ├── PROJECT_PLAN.md
│   ├── DATA_AUDIT.md
│   └── OPEN_QUESTIONS.md
├── scripts/                      skrip audit Sprint 0
├── src/                          mulai Sprint 1
└── .opencode/context/            checkpoint antar sesi
```

Usulan skema listing untuk Sprint 2: field mengikuti tabel di rencana (bagian 5.1). Satu tambahan yang diusulkan, `locationNoteRaw`, untuk menyimpan teks lokasi asli terpisah dari alamat terverifikasi. Satu file Markdown per listing di `src/content/places/`, kategori di satu file data.

## 9. Penyimpangan dari rencana

- Menambah dua skrip di `scripts/` (`sprint0_build_inventory.py` dan `sprint0_verify_inventory.py`) agar inventaris bisa dibangun ulang dan diperiksa terhadap sumber. Keduanya tidak mengubah sumber.
- `docs/PROJECT_PLAN.md` adalah salinan utuh dari `PROJECT_PLAN_DIREKTORI_KULINER_BANDUNG_RAYA.md`. File asli di root tidak diubah.
- Decision log tidak dibuat sebagai file terpisah. Keputusan dicatat di `.opencode/context/DECISIONS.md`.
