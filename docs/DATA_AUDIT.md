# Audit Data Sprint 0

Tanggal audit: 2026-12-18
Sumber: `data/source/KULINERIKUY.txt` (salinan byte-identik dari `KULINERIKUY.txt`, hash SHA-256 `F1979E09E2C2F6BE54A42938FBA19CB8252DDFA7D2F60B1CF3F7BC701315979A`)
Inventaris: `data/inventory.json` dan `data/inventory.csv`

Semua kategori di dokumen ini adalah usulan. Tidak ada kategori, status kunjungan, atau status lokasi yang diputuskan atas nama pemilik proyek.

## 1. Jumlah entri

Terhitung 72 entri bernomor di sumber. Angka ini cocok dengan angka di rencana, dan pemeriksaan `scripts/sprint0_verify_inventory.py` memastikan setiap baris sumber ada tepat satu kali di inventaris, tanpa digabung atau dihilangkan.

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
| Total | 72 |

## 2. Usulan kategori

| ID kategori | Nama | Jumlah usulan |
|---|---|---|
| `mie-miean` | Mie-Miean | 21 |
| `bakso-baso-tahu` | Bakso, Baso Tahu & Kawan-Kawan | 7 |
| `sate-satean` | Sate-Satean | 3 |
| `soto-sop` | Soto, Sop, dan Kolega | 4 |
| `nasi-teman` | Nasi dan Temen-temennya | 6 |
| `jajanan-cemilan` | Jajanan & Camilan | 2 |
| `western-mancanegara` | Western & Mancanegara | 2 |
| `roti-kue-pastry` | Roti, Kue, dan Pastry | 9 |
| `kopi-teh` | Kopi dan Teh | 16 |
| Butuh keputusan | belum ada usulan | 2 |
| Total | | 72 |

Dasar usulan: bagian asal di sumber, kecuali entri yang tercantum di bagian 3. Honorable Mention tidak dipakai sebagai kategori. Kelima entrinya dipetakan satu per satu.

Keyakinan klasifikasi: 58 tinggi, 8 sedang, 4 rendah, 2 tanpa usulan.

## 3. Entri yang perlu ditinjau

| Entri | Usulan | Keyakinan | Pertanyaan |
|---|---|---|---|
| Cuanki Ohang | `mie-miean` | rendah | Rencana menyebutnya ambigu: Mie-Miean atau Bakso, Baso Tahu & Kawan-Kawan. |
| Sambal Mangga Cak Kohar | `nasi-teman` | rendah | Menu yang dicoba belum diketahui. |
| Warung Perkedel Ibu Kokom | `nasi-teman` | rendah | Nasi dan Temen-temennya atau Jajanan & Camilan. |
| Taiyaki/Bungeoppang | `roti-kue-pastry` | rendah | Roti, Kue, dan Pastry atau Jajanan & Camilan. Penulisan nama dengan garis miring juga perlu dipastikan. |
| Terve Chocolate | belum ada | tanpa usulan | Roti, Kue, dan Pastry atau Jajanan & Camilan. Rencana melarang menebak. |
| Reds Dipo Seafood | belum ada | tanpa usulan | Tidak ada kategori seafood, dan kategori baru butuh persetujuan. |
| Mie Baso Bintang Avon | `mie-miean` | sedang | Nama memuat mie dan baso. |
| Mie Baso Akung | `mie-miean` | sedang | Sama seperti di atas. |
| Mie Baso Urat Oboy | `mie-miean` | sedang | Sama seperti di atas. |
| Baso Kang Mus | `bakso-baso-tahu` | sedang | Tertulis di bagian Mie dan Baso pada sumber. |
| D'Okeh | `nasi-teman` | sedang | Sumber menyebutnya "semacam fried chicken like KFC". Bisa juga Western & Mancanegara. |
| Roti Bumbu Bakar Cari Rasa | `roti-kue-pastry` | sedang | Dari nama tampak roti bakar. Perlu dikonfirmasi. |
| Kineruku | `kopi-teh` | sedang | Ada di bagian Kopi dan Teh di sumber. Perlu dipastikan fokus kunjungannya kopi. |
| Sekoteng Bangkok | `jajanan-cemilan` | sedang | Rencana cenderung Jajanan & Camilan, kecuali minuman tradisional ingin dipisah. |

Pada kasus yang rencananya sudah menyarankan kecenderungan (Pempek Sekeloa, Nasi Goreng Bistik AA), usulan diberi keyakinan tinggi.

## 4. Catatan lokasi dan data yang belum pasti

Semua 72 entri berstatus lokasi `unverified`. Teks lokasi asli disimpan apa adanya di `locationNoteRaw` (termasuk ejaan seperti "Jl. DIpatiukur").

- **Tanpa catatan lokasi:** Bolen Lilit Yogya, Bolen Kartika Sari.
- **Nama belum pasti:** Lomie Telkom. Sumber menulis "gatau nama benernya apa".
- **Banyak cabang:** Batagor H. Isan, Batagor Kahuripan, D'Okeh (dua cabang: Jl. Sariwangi dan Jl. Cihanjuang), Kopi Toko Djawa, Kozi Coffee. Entri tidak dipecah per cabang karena rencana melarang memecah tanpa persetujuan.
- **Lokasi bukan satu nama jalan:** Mie Ayam Tulus (Kopo Permai), Waroeng Snoepen (nama kompleks), Batagor Sanjaya Rasa (persimpangan), Lomie Imam Bonjol (pujasera), BBQ Mountain Boys Burger (komplek ruko).
- **Keterangan jam dari sumber:** Kopi Saring Sinar Pagi disebut buka pagi sampai agak siang. Ini catatan pemilik, belum diverifikasi, dan tidak boleh tampil sebagai jam buka.
- **Referensi silang:** Pabrik Kopi Dartoyo disebut bersebelahan dengan Mie Baso Bintang Avon.
- **Wilayah administratif belum dipetakan:** sumber hanya memberi nama jalan atau kawasan. Wilayah (kota atau kabupaten) tidak ditebak. Entri berikut ditandai `regionCheck` karena nama jalan atau kawasannya patut dicek terhadap empat wilayah cakupan awal: Batagor Abrag Stone, D'Okeh, Mie Ayam Tulus, Warung Perkedel Ibu Kokom, BBQ Mountain Boys Burger, Soto Ahri, Fugol Coffee Roasters. Tanda ini bukan klaim bahwa entri tersebut di luar cakupan.
- **Sumedang:** tidak ada entri yang secara eksplisit menyebut Sumedang di sumber. Keputusan cakupan Sumedang tetap terbuka.

## 5. Status kunjungan, lokasi, dan konten

- `visited`: `unconfirmed` untuk semua entri. Rencana mewajibkan konfirmasi pemilik proyek per entri sebelum menjadi `true`. Pertanyaan ini ada di `docs/OPEN_QUESTIONS.md`.
- `locationStatus`: `unverified` untuk semua entri.
- `contentStatus`: `needs_review` untuk semua entri. Tidak ada entri yang boleh tampil publik saat ini.

## 6. Lima ulasan panjang

Pemilik proyek menyebut lima tempat punya ulasan panjang. Sumber tidak memuat nama kelima tempat itu maupun teks ulasannya. Tidak ada entri yang ditandai sebagai pemilik ulasan, dan tidak ada ulasan yang dibuat. Permintaan ada di `docs/OPEN_QUESTIONS.md`.

## 7. Informasi yang masih kurang

Untuk semua entri: konfirmasi pernah dicoba, alamat lengkap, wilayah administratif, tautan peta yang sudah diperiksa, dan catatan personal (opsional). Foto dan tanggal kunjungan hanya bila pemilik proyek ingin menampilkannya. Alamat, koordinat, jam buka, harga, nomor telepon, dan rating sengaja tidak diisi.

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
