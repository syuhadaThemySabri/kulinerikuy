# Project Plan --- Direktori Kuliner Personal Bandung Raya

> **Dokumen kerja untuk AI agent lokal**\
> Status: Draft rencana eksekusi\
> Bahasa produk dan dokumentasi: Bahasa Indonesia\
> Implementasi: bertahap per sprint, dengan persetujuan manusia pada
> setiap milestone\
> Nama publik: **belum diputuskan**. "Kulinerikuy" hanya nama kerja
> internal dan tidak boleh dipakai sebagai identitas publik sebelum
> keputusan penamaan.

---

## 1. Ringkasan proyek

Bangun sebuah situs direktori kuliner statis, gratis, mobile-first, dan
nyaman digunakan di desktop. Situs berisi tempat makan/minum di Bandung
Raya yang **pernah dikunjungi dan dicoba langsung oleh pemilik proyek**.

Ini bukan direktori bisnis umum, layanan pemesanan, agregator ulasan,
atau blog yang setiap entri wajib memiliki artikel panjang. Karakternya
adalah **panduan kuliner personal yang dikurasi dengan penyajian rapi
dan editorial**: personal dalam sudut pandang dan pilihan tempat, tetapi
jelas, konsisten, dan mudah dipakai pengunjung.

Daftar awal berasal dari file `KULINERIKUY.txt` dan memuat 72 entri.
Sebagian besar baru memiliki nama tempat dan petunjuk lokasi. Ada lima
tempat yang menurut pemilik proyek memiliki ulasan lebih panjang, tetapi
teks ulasan tersebut belum tersedia dalam file daftar awal. Jangan
membuat atau mengarang ulasan untuk mengisi kekosongan tersebut.

### Tujuan utama

1.  Menyajikan daftar tempat kuliner yang benar-benar pernah dicoba
    pemilik proyek.
2.  Membantu pengunjung menemukan tempat berdasarkan nama, kategori, dan
    area.
3.  Menyediakan informasi lokasi yang berguna tanpa mengarang alamat,
    koordinat, jam buka, harga, foto, atau fakta lain.
4.  Menampilkan ulasan panjang sebagai konten pilihan, tanpa mewajibkan
    semua entri memiliki ulasan.
5.  Dapat dipublikasikan dan dipelihara tanpa biaya hosting, domain,
    VPS, atau layanan berbayar.

### Prinsip produk

- **Personal, bukan asal-asalan:** pilihan tempat bersifat personal,
  tetapi informasi ditampilkan dengan struktur yang rapi.
- **Pernah dicoba:** tempat hanya boleh masuk direktori utama jika
  pemilik proyek mengonfirmasi pernah mencobanya.
- **Tidak wajib punya ulasan panjang:** listing ringkas adalah format
  yang sah dan diharapkan.
- **Tidak wajib punya foto:** foto asli hanya ditampilkan jika
  tersedia dan memiliki izin/persetujuan yang sesuai.
- **Jangan mengarang:** data yang belum diketahui harus ditandai belum
  tersedia atau perlu diverifikasi.
- **Mudah dijelajahi:** kategori, pencarian, dan area harus mudah
  ditemukan terutama di ponsel.
- **Gratis sebagai batasan keras:** jangan menambahkan layanan
  berbayar atau ketergantungan yang memerlukan biaya untuk menjalankan
  MVP.

---

## 2. Ruang lingkup dan batasan

### 2.1 Cakupan geografis

Target proyek adalah **Bandung Raya**. Untuk tahap awal, gunakan cakupan
operasional berikut:

- Kota Bandung
- Kabupaten Bandung
- Kabupaten Bandung Barat
- Kota Cimahi

**Sumedang belum diputuskan**. Jangan otomatis memasukkan seluruh
wilayah Sumedang hanya karena kadang dikaitkan dengan kawasan Bandung
Raya. Simpan sebagai keputusan terbuka dan minta konfirmasi pemilik
proyek jika ada entri yang berada di wilayah tersebut.

Jangan mengasumsikan semua 72 entri berada di wilayah cakupan. Lakukan
pemetaan lokasi dan tandai entri yang perlu keputusan.

### 2.2 Batasan biaya dan hosting

- Target hosting: GitHub Pages pada paket gratis yang memenuhi
  kebutuhan situs statis.
- Tidak membeli domain. Gunakan alamat bawaan GitHub Pages.
- Tidak menggunakan VPS, database berbayar, server backend berbayar,
  atau layanan dengan kuota berbayar sebagai prasyarat.
- Hindari fitur yang memerlukan API key berbayar.
- Jika memakai layanan pihak ketiga (misalnya peta), MVP cukup
  menggunakan tautan eksternal ke Google Maps atau OpenStreetMap;
  jangan mengandalkan API peta berbayar.
- Jangan menambahkan analytics, font, gambar, atau layanan eksternal
  yang diam-diam membutuhkan pembayaran.
- Dokumentasikan setiap dependensi eksternal dan alasan penggunaannya.

### 2.3 Platform dan pendekatan teknis

Arah yang disepakati:

- Situs statis.
- GitHub sebagai repositori dan GitHub Pages sebagai hosting.
- **Astro** sebagai kandidat utama karena cocok untuk situs konten
  statis dan halaman yang sebagian besar berupa teks/data.
- Konten disimpan sebagai file Markdown dan/atau data terstruktur
  dalam repositori.
- Build dan deployment otomatis melalui GitHub Actions, jika
  konfigurasi tersebut kompatibel dengan GitHub Pages.
- Tidak ada backend, akun pengguna, komentar, sistem rating publik,
  atau dashboard admin pada MVP.

Jangan mulai menulis implementasi sebelum Sprint 0 selesai dan rencana
teknis disetujui.

### 2.4 Bukan bagian dari MVP

Jangan implementasikan hal-hal berikut kecuali diminta secara eksplisit
pada fase lanjutan:

- Akun pengguna, login, profil, dan autentikasi.
- Komentar, rating, voting, atau ulasan dari publik.
- Form kontribusi tempat oleh pengunjung.
- CMS berbasis layanan eksternal.
- Peta interaktif penuh dengan banyak marker.
- Rekomendasi otomatis atau personalisasi berbasis AI.
- Integrasi pemesanan, delivery, atau transaksi.
- Scraping otomatis Google Maps atau platform lain.
- Pengumpulan data bisnis otomatis tanpa verifikasi.
- Aplikasi native Android/iOS.
- Fitur yang menimbulkan biaya operasional.

---

## 3. Identitas, suara, dan pengalaman pengguna

### 3.1 Karakter editorial

Karakter yang dipilih adalah **hybrid**:

- Isi dan kurasi terasa personal: ini adalah tempat-tempat yang pernah
  dicoba dan dipilih pemilik proyek.
- Presentasi terasa matang: hierarki informasi jelas, tipografi rapi,
  navigasi konsisten, dan tidak terasa seperti catatan mentah.
- Bahasa boleh santai dan akrab, tetapi tetap mudah dimengerti.
- Hindari gaya promosi berlebihan, klaim "terbaik", atau bahasa iklan
  yang tidak didukung pengalaman.
- Jangan mengubah catatan personal menjadi klaim objektif universal.

### 3.2 Nama proyek

Nama publik belum dipilih. Karena itu:

- Gunakan nama netral sementara seperti `Bandung Food Guide` atau
  konfigurasi `siteTitle` yang mudah diganti.
- Jangan menampilkan "Kulinerikuy" sebagai nama publik final.
- Jangan mengunci nama proyek di banyak komponen. Simpan dalam satu
  konfigurasi.
- Pemilik proyek akan menentukan nama sebelum peluncuran publik.
- Pemeriksaan ketersediaan nama, domain, akun media sosial, dan
  potensi konflik merek merupakan pekerjaan terpisah sebelum
  publikasi, bukan asumsi agent.

### 3.3 Prinsip UI/UX

- Mobile-first; desain harus berfungsi baik pada lebar layar kecil.
- Desktop tetap harus terasa lapang, seimbang, dan nyaman.
- Navigasi utama sederhana.
- Pencarian mudah dijangkau.
- Kategori dapat dipahami tanpa penjelasan panjang.
- Kartu listing tidak boleh terlihat kosong atau rusak ketika foto
  tidak tersedia.
- Foto bukan syarat untuk menampilkan listing.
- Jangan menggunakan foto stok seolah-olah foto tempat atau makanan
  yang benar-benar dikunjungi.
- Informasi penting seperti nama, jenis kuliner, area, dan tautan peta
  harus mudah dipindai.
- Hindari animasi berat, carousel yang tidak perlu, dan elemen
  dekoratif yang menghambat aksesibilitas.

---

## 4. Taksonomi kategori yang disepakati

Gunakan sembilan kategori berikut sebagai **kategori utama awal**. Ejaan
dan gaya penamaan dipertahankan sesuai keputusan pemilik proyek.

---

ID Nama kategori Cakupan awal / contoh

---

`mie-miean` Mie-Miean Mie ayam, bakmi, lomie,
ramen, dan hidangan
berbasis mie.

`bakso-baso-tahu` Bakso, Baso Tahu & Bakso, baso tahu,
Kawan-Kawan cuanki, batagor, dan
hidangan sejenis yang
secara editorial cocok
dikelompokkan di sini.

`sate-satean` Sate-Satean Berbagai jenis sate.

`soto-sop` Soto, Sop, dan Kolega Soto, sop, dan hidangan
berkuah sejenis.

`nasi-teman` Nasi dan Temen-temennya Nasi goreng, nasi
dengan lauk, ayam,
bebek, pecel, perkedel,
dan hidangan makan
utama yang belum
memiliki kategori lebih
spesifik.

`jajanan-cemilan` Jajanan & Camilan Pempek, sekoteng,
kudapan, jajanan kaki
lima, dan camilan.

`western-mancanegara` Western & Mancanegara Burger, pizza, dan
hidangan internasional
lain yang belum
memiliki kategori
khusus.

`roti-kue-pastry` Roti, Kue, dan Pastry Roti, bakery, pastry,
bolen, cheesecake, dan
dessert/manisan yang
cocok masuk kelompok
ini.

`kopi-teh` Kopi dan Teh Kedai kopi, roastery,
kedai teh, dan tempat
yang fokus pada kopi
atau teh.

---

### 4.1 Aturan klasifikasi

1.  Setiap listing memiliki satu **kategori utama** untuk navigasi dan
    tampilan utama.
2.  Listing boleh memiliki beberapa tag untuk menjelaskan jenis makanan,
    suasana, konteks kunjungan, atau karakter tempat.
3.  Jangan memaksa semua jenis makanan masuk ke kategori yang secara
    semantik tidak cocok. Jika ragu, buat daftar pertanyaan untuk
    pemilik proyek.
4.  "Honorable Mention" bukan kategori. Entri di bagian tersebut harus
    diklasifikasikan ke kategori utama yang paling sesuai.
5.  Jangan membuat kategori baru tanpa persetujuan pemilik proyek.
6.  Kategori adalah alat navigasi, bukan penilaian kualitas atau
    peringkat.
7.  Nama kategori boleh terasa akrab, tetapi deskripsi/cakupannya harus
    menjelaskan isi kategori secara jelas.
8.  Jangan membuat kategori "Bakso dan Olahan Ikan"; nama itu tidak
    disetujui. Gunakan nama kategori nomor 2 di atas.

### 4.2 Kasus klasifikasi yang perlu ditinjau manusia

Berikut adalah arahan awal, bukan keputusan final untuk setiap entri:

- Mie baso/bakmi yang identitas utamanya mie: cenderung `Mie-Miean`.
- Cuanki Ohang: perlu ditinjau apakah tetap di `Mie-Miean` atau
  `Bakso, Baso Tahu & Kawan-Kawan`, bergantung pada karakter menu yang
  ingin ditonjolkan.
- Baso tahu dan batagor: cenderung `Bakso, Baso Tahu & Kawan-Kawan`.
- Pempek Sekeloa: cenderung `Jajanan & Camilan`.
- Nasi Goreng Bistik AA: cenderung `Nasi dan Temen-temennya`.
- Terve Chocolate: perlu ditinjau apakah `Roti, Kue, dan Pastry` atau
  `Jajanan & Camilan`; jangan menebak tanpa keputusan editorial.
- Reds Dipo Seafood: perlu ditinjau; jangan otomatis membuat kategori
  seafood. Pertimbangkan kategori yang paling sesuai setelah pemilik
  proyek memberi konteks.
- Sekoteng Bangkok: cenderung `Jajanan & Camilan`, kecuali pemilik
  proyek ingin mengelompokkan minuman tradisional dengan kategori
  minuman.
- Sambal Mangga Cak Kohar: klasifikasi perlu ditinjau berdasarkan
  konteks tempat dan menu yang dicoba.
- Warung Perkedel Ibu Kokom: cenderung `Nasi dan Temen-temennya` atau
  `Jajanan & Camilan`, sesuai konteks pengalaman makan.

Agent harus menghasilkan laporan usulan klasifikasi dan menandai kasus
ambigu. Jangan menghapus atau memindahkan data sumber secara permanen
sebelum disetujui.

---

## 5. Model konten dan struktur data

Gunakan model yang sederhana, konsisten, mudah diedit, dan tidak
mengunci situs pada satu framework secara berlebihan.

### 5.1 Dua jenis konten utama

#### A. Listing kuliner

Format utama untuk semua tempat. Listing singkat tetap valid.

Field yang disarankan:

---

Field Wajib? Keterangan

---

`id` Ya Slug unik, stabil,
huruf kecil dan tanda
hubung.

`name` Ya Nama tempat sebagaimana
dicatat pemilik proyek.

`category` Ya Salah satu ID kategori
yang disetujui.

`foodTypes` Tidak Jenis makanan/minuman
spesifik.

`tags` Tidak Tag editorial yang
membantu
pencarian/filter.

`area` Tidak Nama area populer,
misalnya Dipatiukur
atau Cihapit.

`district` Tidak Kecamatan, jika telah
diverifikasi.

`cityOrRegency` Tidak Kota/kabupaten, jika
telah diverifikasi.

`addressText` Tidak Alamat/petunjuk lokasi
yang tersedia.
Pertahankan catatan
sumber bila belum
lengkap.

`mapsUrl` Tidak Tautan peta yang telah
diperiksa.

`locationStatus` Ya `unverified`,
`partially_verified`,
atau `verified`.

`visited` Ya Harus `true` untuk
listing publik; jika
belum dikonfirmasi,
jangan tampilkan.

`personalNote` Tidak Catatan pendek
berdasarkan pengalaman
pemilik proyek.

`review` Tidak Ulasan panjang jika
tersedia dan telah
disetujui.

`photos` Tidak Foto asli yang boleh
dipublikasikan.

`featured` Tidak Boolean untuk kurasi
halaman utama. Default
`false`.

`contentStatus` Ya `draft`,
`needs_review`, atau
`published`.

`sourceNotes` Tidak Catatan asal data/hal
yang perlu
dikonfirmasi; tidak
harus tampil ke publik.

---

Field tambahan boleh diajukan jika memang diperlukan, tetapi jangan
menambah kompleksitas tanpa alasan.

#### B. Cerita / ulasan panjang

Ulasan panjang bukan entitas yang harus berdiri sendiri. Idealnya ia
terhubung ke listing kuliner yang bersangkutan.

Konten ulasan panjang dapat memiliki:

- Judul.
- Ringkasan.
- Isi artikel.
- Tanggal kunjungan, jika diketahui dan ingin ditampilkan.
- Foto, jika tersedia dan boleh dipublikasikan.
- Referensi ke `listing id`.
- Status editorial.

Jangan menulis tanggal kunjungan, harga, menu yang dipesan, rasa,
suasana, atau detail lain jika tidak ada dalam catatan pemilik proyek.

### 5.2 Status lokasi

Gunakan status berikut:

- `unverified`: baru berupa catatan lokasi dari daftar awal; belum
  dicek.
- `partially_verified`: sebagian informasi lokasi sudah diperiksa,
  tetapi belum cukup untuk dianggap lengkap.
- `verified`: nama cabang dan lokasi telah diperiksa oleh pemilik
  proyek atau melalui proses verifikasi yang disetujui.

Status verifikasi bukan klaim bahwa bisnis masih buka. Jangan
menampilkan "buka sekarang" atau jam operasional tanpa sumber yang jelas
dan tanggal pemeriksaan.

### 5.3 Status konten

- `draft`: masih dalam pengolahan internal.
- `needs_review`: menunggu keputusan atau verifikasi manusia.
- `published`: boleh ditampilkan di situs.

Hanya `published` dan `visited: true` yang boleh masuk direktori publik.

### 5.4 Foto dan hak penggunaan

- Foto bersifat opsional.
- Jangan mengambil foto dari pencarian gambar lalu menggunakannya
  sebagai foto tempat.
- Jangan menyalin foto dari Google Maps, media sosial, atau situs
  pihak lain tanpa dasar izin yang jelas.
- Foto milik pemilik proyek dapat digunakan setelah pemilik proyek
  menyetujuinya.
- Jika tidak ada foto, gunakan desain kartu berbasis teks/warna/ikon
  yang konsisten; jangan memakai placeholder yang memberi kesan foto
  asli.
- Simpan atribusi atau catatan lisensi jika foto dari sumber
  berlisensi digunakan pada fase berikutnya.

---

## 6. Fitur produk

### 6.1 Fitur MVP wajib

1.  **Homepage**
    - Identitas/intro singkat proyek.
    - Kolom pencarian.
    - Akses ke kategori.
    - Pilihan listing atau cerita unggulan bila tersedia.
    - Penjelasan singkat bahwa tempat yang ditampilkan adalah tempat
      yang pernah dicoba pemilik proyek.
2.  **Halaman direktori**
    - Menampilkan semua listing berstatus `published`.
    - Pencarian berdasarkan nama.
    - Filter kategori.
    - Filter area jika data area cukup konsisten.
3.  **Halaman kategori**
    - Nama dan deskripsi kategori.
    - Daftar listing dalam kategori.
4.  **Halaman detail listing**
    - Nama tempat.
    - Kategori dan jenis kuliner.
    - Area/petunjuk lokasi yang tersedia.
    - Tautan peta jika sudah diverifikasi.
    - Catatan personal atau ulasan jika tersedia.
    - Foto jika tersedia.
5.  **Halaman cerita/ulasan**
    - Daftar ulasan panjang yang sudah disetujui.
    - Halaman detail ulasan.
    - Tautan kembali ke listing terkait.
6.  **Responsif**
    - Layak digunakan di ponsel dan desktop.
7.  **SEO dasar**
    - Title dan description yang relevan.
    - Open Graph dasar.
    - Sitemap dan robots.txt jika sesuai konfigurasi static site.
8.  **Aksesibilitas dasar**
    - Navigasi keyboard.
    - Kontras teks memadai.
    - Label input pencarian.
    - Struktur heading semantik.
    - Alt text yang tepat untuk foto; jangan mengarang isi foto.
9.  **Halaman informasi**
    - Tentang proyek.
    - Prinsip kurasi dan penjelasan bahwa listing berdasarkan
      pengalaman pribadi.
    - Cara membaca status informasi lokasi, jika status tersebut
      ditampilkan.

### 6.2 Fitur opsional setelah MVP

- Filter berdasarkan jenis makanan atau tag.
- Koleksi kurasi seperti "sekitar Dipatiukur", "buat sarapan", atau
  "tempat ngopi".
- Peta sederhana berbasis tautan/embedding yang tidak memerlukan API
  berbayar.
- Penanda "cerita tersedia" pada kartu listing.
- Filter berdasarkan tipe pengalaman (makan berat, camilan,
  nongkrong), jika pemilik proyek menyetujuinya.

Jangan implementasikan fitur opsional sebelum fitur MVP selesai dan
diuji.

---

## 7. Prinsip visual dan konten

### 7.1 Tampilan listing

Kartu listing minimal memuat:

- Nama tempat.
- Nama kategori atau jenis makanan.
- Area/petunjuk lokasi, jika tersedia.
- Indikator bahwa cerita panjang tersedia, bila memang ada.
- Tautan ke detail.

Jangan menampilkan rating bintang, skor, harga, jarak, jam buka, atau
label "favorit" kecuali datanya benar-benar tersedia dan pemilik proyek
menyetujui penggunaannya.

### 7.2 Foto tidak tersedia

Jika listing tidak memiliki foto:

- Kartu tetap harus terlihat disengaja dan utuh.
- Jangan sisakan kotak gambar kosong yang merusak layout.
- Jangan gunakan foto generik sebagai pengganti foto tempat.
- Prioritaskan nama, kategori, dan petunjuk lokasi.

### 7.3 Bahasa

- Gunakan Bahasa Indonesia yang natural.
- Pertahankan nama kategori sesuai keputusan.
- Gunakan ejaan konsisten: "Jajanan & Camilan", "Roti, Kue, dan
  Pastry", "Kopi dan Teh".
- Suara personal boleh muncul pada intro, catatan, dan ulasan.
- Hindari klaim absolut seperti "paling enak se-Bandung" kecuali
  secara jelas merupakan opini pribadi dan disampaikan sebagai opini,
  bukan fakta.

---

## 8. Sprint plan

Sprint dirancang berurutan. Agent harus menyelesaikan deliverable dan
acceptance criteria satu sprint sebelum berpindah ke sprint berikutnya.
Jika ada keputusan yang memerlukan pemilik proyek, berhenti pada titik
tersebut dan ajukan pertanyaan ringkas beserta opsi dan konsekuensinya.

### Sprint 0 --- Audit sumber, keputusan produk, dan persiapan

**Tujuan:** memahami data awal dan mengunci keputusan yang diperlukan
sebelum implementasi.

**Pekerjaan:**

1.  Temukan dan baca file sumber `KULINERIKUY.txt` secara utuh.
2.  Catat seluruh entri tanpa menghilangkan catatan lokasi atau komentar
    personal.
3.  Verifikasi jumlah entri berdasarkan file sumber; jumlah awal yang
    diketahui adalah 72.
4.  Buat salinan data mentah yang tidak dimodifikasi sebagai referensi.
5.  Buat inventaris dengan kolom:
    - nama asli;
    - kategori asal;
    - catatan lokasi asli;
    - kategori baru yang diusulkan;
    - tingkat keyakinan klasifikasi;
    - pertanyaan/ambiguity;
    - status kunjungan;
    - status lokasi;
    - status konten.
6.  Terapkan sembilan kategori yang disepakati sebagai taxonomy awal.
7.  Identifikasi entri yang ambigu dan jangan memutuskan secara sepihak.
8.  Catat lima ulasan panjang yang disebut pemilik proyek sebagai konten
    yang perlu diminta; teksnya belum ada dalam file daftar.
9.  Buat daftar informasi yang masih kurang, tetapi jangan mengarangnya.
10. Usulkan struktur repository dan struktur data.
11. Buat dokumen keputusan terbuka (decision log).

**Deliverables:**

- `docs/PROJECT_PLAN.md` --- rencana ini.
- `docs/DATA_AUDIT.md` --- hasil audit data.
- `docs/OPEN_QUESTIONS.md` --- pertanyaan yang perlu keputusan pemilik
  proyek.
- `data/source/` --- salinan sumber mentah jika aman dan diizinkan.
- `data/` --- inventaris terstruktur awal, belum tentu data publik.

**Acceptance criteria:**

- Semua 72 entri terhitung dan dapat ditelusuri ke sumber.
- Tidak ada nama tempat yang hilang atau digabung tanpa catatan.
- Semua entri memiliki kategori usulan atau status "butuh keputusan".
- "Honorable Mention" tidak diperlakukan sebagai kategori publik.
- Lima ulasan panjang tidak dibuat-buat.
- Semua ketidakpastian dicatat eksplisit.
- Tidak ada implementasi UI sebelum audit ini disetujui.

### Sprint 1 --- Definisi arsitektur dan fondasi repository

**Tujuan:** menyiapkan proyek statis yang dapat dibangun dan dideploy
secara gratis.

**Pekerjaan:**

1.  Konfirmasi Astro sebagai framework.
2.  Periksa persyaratan terbaru GitHub Pages untuk deployment Astro
    melalui GitHub Actions.
3.  Buat repository dengan struktur yang sederhana.
4.  Siapkan package manager dan lockfile.
5.  Siapkan konfigurasi build.
6.  Siapkan workflow GitHub Actions untuk build dan deployment.
7.  Atur base path GitHub Pages dengan benar jika repository
    dipublikasikan sebagai project site.
8.  Pastikan tidak ada secret atau API key yang dibutuhkan.
9.  Tambahkan README berisi cara menjalankan proyek lokal, build, dan
    deployment.
10. Tambahkan `.gitignore`, lisensi proyek bila diputuskan, dan aturan
    kontribusi internal sederhana jika berguna.

**Struktur awal yang disarankan:**

```text
/
├── public/
│   ├── favicon.svg
│   └── images/
├── src/
│   ├── components/
│   ├── layouts/
│   ├── pages/
│   ├── content/
│   │   ├── places/
│   │   └── stories/
│   ├── data/
│   │   ├── categories.*
│   │   └── site.*
│   └── styles/
├── docs/
│   ├── PROJECT_PLAN.md
│   ├── DATA_AUDIT.md
│   └── OPEN_QUESTIONS.md
├── .github/
│   └── workflows/
├── astro.config.*
├── package.json
└── README.md
```

Agent boleh menyesuaikan ekstensi dan struktur berdasarkan konvensi
Astro yang dipilih, tetapi jangan memecah data secara berlebihan.

**Acceptance criteria:**

- Instalasi dependensi berhasil.
- Server development dapat dijalankan lokal.
- Build produksi berhasil.
- Workflow deployment berhasil pada repository uji/branch yang
  disepakati.
- URL GitHub Pages dan base path tidak menghasilkan asset rusak.
- Tidak ada layanan berbayar atau secret wajib.
- README cukup jelas untuk menjalankan proyek dari komputer baru.

### Sprint 2 --- Skema data dan migrasi daftar awal

**Tujuan:** mengubah daftar mentah menjadi data terstruktur tanpa
kehilangan informasi atau menambah fakta yang tidak diketahui.

**Pekerjaan:**

1.  Finalisasi schema untuk listing, kategori, tag, dan cerita.
2.  Tambahkan validasi schema saat build.
3.  Buat satu file data per listing atau format terstruktur lain yang
    mudah dirawat.
4.  Pertahankan nama tempat dan catatan lokasi sebagaimana sumber.
5.  Buat slug yang stabil dan unik.
6.  Tandai `visited: true` hanya berdasarkan konfirmasi pemilik proyek
    bahwa daftar tersebut berisi tempat yang telah dicoba. Jika ada
    pengecualian, minta konfirmasi.
7.  Set status lokasi awal ke `unverified`, kecuali sudah ada bukti
    pemeriksaan.
8.  Set status konten awal ke `draft` atau `needs_review`; jangan
    langsung publikasikan semua.
9.  Klasifikasikan berdasarkan sembilan kategori.
10. Tandai kasus ambigu untuk keputusan manusia.
11. Simpan catatan lokasi mentah terpisah dari alamat terverifikasi bila
    perlu.
12. Pastikan entri dengan cabang ganda atau nama yang belum pasti tidak
    dipecah/dipastikan tanpa persetujuan.

**Acceptance criteria:**

- Jumlah entri data sama dengan jumlah entri sumber (72), kecuali
  pemilik proyek menyetujui perubahan.
- Tidak ada duplikasi slug.
- Semua kategori merujuk ID kategori valid.
- Semua entri memiliki status lokasi dan status konten.
- Tidak ada alamat, koordinat, jam buka, harga, nomor telepon, atau
  URL peta yang diada-adakan.
- Catatan asli tetap dapat dibandingkan dengan data hasil migrasi.
- Build gagal dengan pesan yang jelas jika data wajib tidak valid.

### Sprint 3 --- Sistem desain dan komponen UI

**Tujuan:** membangun fondasi visual yang konsisten dan responsif.

**Pekerjaan:**

1.  Buat arahan visual sederhana: warna, tipografi, spacing, border,
    radius, dan elevation.
2.  Buat layout global.
3.  Buat header dan navigasi mobile/desktop.
4.  Buat footer.
5.  Buat komponen kartu listing.
6.  Buat komponen kategori.
7.  Buat komponen pencarian dan filter.
8.  Buat komponen label/tag.
9.  Buat komponen metadata lokasi.
10. Pastikan komponen tidak bergantung pada foto agar tetap bagus untuk
    listing tanpa foto.
11. Buat state kosong, loading bila relevan, dan state tidak ditemukan.
12. Gunakan HTML semantik dan aksesibilitas dasar.

**Acceptance criteria:**

- Komponen dapat digunakan ulang dan tidak menggandakan markup secara
  tidak perlu.
- Tampilan berfungsi pada viewport ponsel kecil, tablet, dan desktop.
- Tidak ada horizontal overflow.
- Navigasi dapat digunakan dengan keyboard.
- Fokus keyboard terlihat.
- Kartu tanpa foto tidak terlihat rusak.
- Tidak ada placeholder foto yang dapat disalahartikan sebagai foto
  asli.

### Sprint 4 --- Homepage dan direktori utama

**Tujuan:** pengunjung dapat memahami proyek dan mulai menemukan tempat.

**Pekerjaan:**

1.  Bangun homepage.
2.  Tampilkan intro singkat yang menjelaskan kurasi personal.
3.  Tambahkan pencarian.
4.  Tampilkan sembilan kategori.
5.  Tampilkan listing pilihan hanya jika statusnya sudah disetujui
    `published`.
6.  Bangun halaman direktori semua listing.
7.  Implementasikan pencarian nama.
8.  Implementasikan filter kategori.
9.  Tambahkan filter area hanya jika data area cukup konsisten.
10. Pastikan filter dapat dikombinasikan dan dapat di-reset.
11. Tambahkan empty state yang membantu pengunjung mengubah kata
    kunci/filter.

**Acceptance criteria:**

- Pencarian nama bekerja tanpa membedakan huruf besar/kecil.
- Filter kategori bekerja sesuai data.
- Kombinasi filter tidak menghasilkan hasil yang salah.
- Listing draft/needs_review tidak tampil.
- Listing yang belum dikonfirmasi pernah dicoba tidak tampil.
- Pengunjung dapat kembali ke direktori dengan mudah.
- Pengalaman mobile tidak membutuhkan interaksi yang presisi atau
  sulit dijangkau.

### Sprint 5 --- Detail listing, lokasi, dan kategori

**Tujuan:** setiap tempat memiliki halaman detail yang informatif tanpa
memaksakan kelengkapan data.

**Pekerjaan:**

1.  Buat halaman detail listing.
2.  Tampilkan nama, kategori, jenis makanan, tag, dan catatan yang
    tersedia.
3.  Tampilkan petunjuk lokasi asli bila alamat lengkap belum tersedia.
4.  Tampilkan tautan Google Maps hanya jika URL telah diperiksa.
5.  Bedakan informasi lokasi yang belum diverifikasi dari yang sudah
    diverifikasi dengan cara yang tidak mengganggu.
6.  Buat halaman kategori dengan deskripsi cakupan.
7.  Tambahkan navigasi ke tempat lain dalam kategori yang sama.
8.  Tangani listing dengan beberapa cabang secara eksplisit.
9.  Jangan mengklaim suatu cabang masih beroperasi tanpa pemeriksaan
    terkini.

**Acceptance criteria:**

- Setiap listing published memiliki halaman detail yang dapat dibuka.
- Link peta tidak dibuat dari tebakan nama/alamat.
- Jika lokasi belum lengkap, situs menampilkan informasi yang memang
  tersedia tanpa menyamarkannya sebagai alamat pasti.
- Halaman kategori hanya menampilkan listing yang sesuai.
- URL dan slug stabil serta tidak duplikatif.
- Tidak ada klaim jam buka atau status operasional tanpa verifikasi.

### Sprint 6 --- Cerita dan ulasan panjang

**Tujuan:** memberi tempat khusus bagi ulasan yang lebih mendalam tanpa
membuat semua listing wajib memiliki artikel.

**Pekerjaan:**

1.  Siapkan struktur konten cerita.
2.  Hubungkan setiap cerita ke listing terkait.
3.  Minta pemilik proyek menyediakan teks lima ulasan panjang yang sudah
    ada.
4.  Jangan mengarang atau memperluas ulasan hanya berdasarkan nama
    tempat.
5.  Rapikan format, heading, paragraf, dan foto setelah menerima materi.
6.  Buat halaman daftar cerita.
7.  Buat halaman detail cerita.
8.  Tampilkan indikator "Ada cerita" pada listing terkait.
9.  Pastikan listing tanpa cerita tetap terasa lengkap sebagai listing
    ringkas.

**Acceptance criteria:**

- Cerita yang tampil telah disetujui pemilik proyek.
- Setiap cerita terhubung ke listing yang benar.
- Tidak ada detail pengalaman yang ditambahkan tanpa sumber.
- Halaman cerita nyaman dibaca di ponsel dan desktop.
- Listing tanpa cerita tidak menampilkan tautan kosong.

### Sprint 7 --- Poles pengalaman, aksesibilitas, SEO, dan performa

**Tujuan:** memastikan situs layak dipakai publik.

**Pekerjaan:**

1.  Audit responsive layout.
2.  Audit aksesibilitas dasar.
3.  Audit metadata SEO.
4.  Tambahkan sitemap dan robots.txt bila sesuai.
5.  Tambahkan Open Graph metadata dan preview sosial.
6.  Optimalkan ukuran gambar yang benar-benar digunakan.
7.  Pastikan gambar memiliki alt text yang sesuai.
8.  Kurangi JavaScript dan dependensi yang tidak diperlukan.
9.  Periksa broken links dan route.
10. Periksa halaman 404.
11. Periksa tampilan tanpa gambar dan tanpa JavaScript jika
    memungkinkan.
12. Uji pencarian/filter dengan dataset lengkap.
13. Uji build dengan semua data.
14. Audit konten untuk klaim yang tidak didukung.

**Acceptance criteria:**

- Tidak ada broken link internal.
- Tidak ada asset penting yang gagal dimuat di GitHub Pages.
- Tidak ada overflow horizontal pada ukuran layar umum.
- Semua kontrol utama dapat digunakan dengan keyboard.
- Metadata halaman utama, kategori, listing, dan cerita terisi secara
  wajar.
- Tidak ada foto tanpa hak penggunaan yang jelas.
- Tidak ada data fiktif atau klaim yang tidak didukung.

### Sprint 8 --- Uji penerimaan dan peluncuran

**Tujuan:** menyiapkan publikasi pertama secara terkendali.

**Pekerjaan:**

1.  Tinjau seluruh listing yang akan dipublikasikan.
2.  Konfirmasi nama publik proyek.
3.  Konfirmasi cakupan geografis, khususnya entri yang mungkin berada di
    luar empat wilayah awal.
4.  Tinjau klasifikasi kategori.
5.  Tinjau alamat/petunjuk lokasi dan tautan peta.
6.  Tinjau lima ulasan panjang setelah teks tersedia.
7.  Uji situs dari perangkat mobile dan desktop.
8.  Uji navigasi, pencarian, filter, halaman detail, dan tautan
    eksternal.
9.  Periksa konfigurasi GitHub Pages.
10. Buat checklist peluncuran.
11. Deploy setelah persetujuan pemilik proyek.
12. Catat URL publik dan langkah pemeliharaan.

**Acceptance criteria:**

- Pemilik proyek menyetujui nama publik.
- Pemilik proyek menyetujui daftar listing yang dipublikasikan.
- Semua listing publik sudah dikonfirmasi pernah dicoba.
- Tidak ada entri ambigu yang dipublikasikan tanpa keputusan.
- Seluruh fitur MVP lulus uji.
- Deployment GitHub Pages berhasil.
- Tidak ada biaya layanan yang muncul.
- README dan dokumentasi pemeliharaan diperbarui.

### Sprint 9 --- Pemeliharaan dan pengembangan lanjutan (opsional)

**Tujuan:** membuat proses penambahan dan koreksi data tetap ringan.

Kemungkinan pekerjaan:

- Template penambahan listing.
- Panduan editorial untuk catatan personal.
- Koleksi kurasi.
- Tag dan filter jenis kuliner.
- Peta sederhana.
- Perbaikan pengalaman pencarian.
- Penambahan foto milik pemilik proyek.
- Pembaruan status lokasi secara berkala bila memang dibutuhkan.

Sprint ini tidak boleh dimulai otomatis. Prioritaskan berdasarkan
masalah nyata yang ditemukan setelah situs digunakan.

---

## 9. Aturan kerja untuk AI agent lokal

Instruksi berikut berlaku pada semua sprint.

### 9.1 Cara bekerja

1.  Baca dokumen ini sebelum melakukan perubahan.
2.  Periksa isi repository dan file sumber sebelum mengasumsikan
    struktur.
3.  Kerjakan hanya sprint yang diminta atau yang sudah disetujui.
4.  Jangan melompati sprint yang memiliki acceptance criteria belum
    terpenuhi.
5.  Sebelum mengubah banyak file, berikan ringkasan pendek rencana
    perubahan.
6.  Setelah selesai, jalankan pemeriksaan/build/test yang relevan.
7.  Laporkan file yang dibuat/diubah, perintah yang dijalankan, hasil
    test, dan hal yang masih tertunda.
8.  Jangan mengklaim test berhasil jika tidak benar-benar dijalankan.
9.  Jangan menghapus data sumber atau melakukan refactor besar tanpa
    alasan dan persetujuan.
10. Jika menemukan konflik antara dokumen, data, dan asumsi teknis,
    berhenti dan laporkan.

### 9.2 Batas kewenangan agent

Agent boleh:

- Membuat struktur proyek.
- Mengusulkan skema data.
- Membuat komponen dan halaman sesuai sprint.
- Mengklasifikasikan data sebagai usulan.
- Menjalankan build dan test.
- Memperbaiki bug implementasi.
- Memperbarui dokumentasi teknis.

Agent tidak boleh tanpa persetujuan:

- Mengarang ulasan atau pengalaman kunjungan.
- Mengarang alamat, koordinat, harga, jam operasional, nomor telepon,
  atau rating.
- Menyatakan tempat masih buka berdasarkan data lama.
- Mengubah nama publik proyek.
- Mengubah cakupan geografis.
- Menambah kategori baru atau mengubah taxonomy yang disepakati.
- Menghapus entri dari daftar.
- Mengubah status `visited` menjadi `true` jika belum dikonfirmasi.
- Mempublikasikan konten yang masih `draft` atau `needs_review`.
- Menambahkan layanan berbayar.
- Mengunggah atau menerbitkan foto yang hak penggunaannya tidak jelas.
- Melakukan deploy publik sebelum persetujuan pemilik proyek.

### 9.3 Format laporan akhir setiap sprint

Agent harus melaporkan:

```text
SPRINT:
STATUS: Complete / Blocked / Needs Review

RINGKASAN:
- ...

FILE DIBUAT/DIUBAH:
- ...

VALIDASI:
- Perintah:
- Hasil:
- Test/build:

KEPUTUSAN YANG DIBUTUHKAN:
- ...

RISIKO / CATATAN:
- ...

REKOMENDASI SPRINT BERIKUTNYA:
- ...
```

### 9.4 Definition of Done umum

Sebuah pekerjaan dianggap selesai hanya jika:

- Implementasi sesuai tujuan sprint.
- Tidak ada data yang dikarang.
- Build/test yang relevan dijalankan dan hasilnya dilaporkan.
- Dokumentasi terkait diperbarui.
- Tidak ada perubahan di luar scope tanpa penjelasan.
- Acceptance criteria sprint terpenuhi atau sisa pekerjaan dinyatakan
  eksplisit sebagai blocker.

---

## 10. Risiko dan mitigasi

---

Risiko Mitigasi

---

Data awal hanya berupa nama dan Pertahankan catatan mentah; tandai
petunjuk lokasi lokasi belum diverifikasi; jangan
mengarang alamat.

Beberapa nama tempat/cabang belum Tandai sebagai perlu konfirmasi,
pasti jangan membuat entitas baru
berdasarkan dugaan.

Lima ulasan panjang belum ada di Minta teks dari pemilik proyek;
file daftar jangan membuat ulasan sintetis.

Banyak listing tidak punya foto Desain kartu dan halaman yang tetap
baik tanpa foto.

Kategori tumpang tindih Satu kategori utama ditambah tag;
kasus ambigu ditinjau manusia.

Cakupan Bandung Raya tidak seragam Gunakan empat wilayah awal dan
tunda keputusan Sumedang.

Nama proyek belum final Gunakan konfigurasi nama sementara
yang mudah diganti.

GitHub Pages memiliki base path Uji konfigurasi deployment dan
khusus seluruh asset pada URL Pages.

Agent melakukan scope creep Terapkan sprint, acceptance
criteria, dan persetujuan manusia.

Situs statis sulit diedit oleh Mulai dengan file Markdown/data
nonteknis yang mudah dibaca; pertimbangkan
CMS Git-based hanya jika kebutuhan
nyata muncul.

---

---

## 11. Keputusan yang sudah disepakati

Keputusan berikut dianggap sebagai baseline sampai pemilik proyek
mengubahnya:

- [x] Proyek berupa direktori/panduan kuliner personal.
- [x] Hanya tempat yang pernah dicoba pemilik proyek yang boleh masuk
      direktori publik.
- [x] Karakter editorial hybrid: personal tetapi presentasi rapi.
- [x] Target geografis Bandung Raya.
- [x] Arah hosting GitHub Pages.
- [x] Tidak mengeluarkan biaya hosting, domain, VPS, atau layanan
      berbayar.
- [x] Mobile-first, desktop tetap diperhatikan.
- [x] Listing singkat boleh tanpa ulasan panjang.
- [x] Foto bukan persyaratan listing.
- [x] Ada dua jenis konten: listing dan cerita/ulasan panjang.
- [x] Kategori utama awal berjumlah sembilan:
  1.  Mie-Miean
  2.  Bakso, Baso Tahu & Kawan-Kawan
  3.  Sate-Satean
  4.  Soto, Sop, dan Kolega
  5.  Nasi dan Temen-temennya
  6.  Jajanan & Camilan
  7.  Western & Mancanegara
  8.  Roti, Kue, dan Pastry
  9.  Kopi dan Teh
- [x] "Honorable Mention" bukan kategori.
- [x] Nama publik belum diputuskan; "Kulinerikuy" hanya nama kerja
      lama.
- [x] Belum waktunya membuat kode sebelum audit dan perencanaan
      disetujui.

---

## 12. Pertanyaan terbuka sebelum publikasi

Pertanyaan ini tidak harus semuanya dijawab sebelum Sprint 0, tetapi
harus diselesaikan sebelum keputusan terkait diterapkan:

1.  Apakah Sumedang akan termasuk cakupan publik?
2.  Apa nama publik proyek?
3.  Apa lima tempat yang memiliki ulasan panjang, dan di mana teks
    lengkapnya?
4.  Apakah semua 72 entri memang sudah pernah dicoba langsung oleh
    pemilik proyek?
5.  Bagaimana klasifikasi final untuk entri ambigu seperti Cuanki Ohang,
    Terve Chocolate, Reds Dipo Seafood, Sambal Mangga Cak Kohar, dan
    Warung Perkedel Ibu Kokom?
6.  Apakah pemilik proyek ingin menampilkan tanggal kunjungan jika
    diketahui?
7.  Apakah catatan personal singkat akan ditulis untuk semua listing
    atau hanya listing tertentu?
8.  Apakah area populer cukup untuk navigasi awal, atau perlu filter
    kecamatan setelah data diverifikasi?

Agent harus mengumpulkan pertanyaan tersebut dalam
`docs/OPEN_QUESTIONS.md` dan tidak menghalangi pekerjaan yang tidak
bergantung pada jawabannya.

---

## 13. Prompt awal untuk AI agent

Gunakan instruksi berikut saat memulai pekerjaan dengan agent lokal:

> Baca `docs/PROJECT_PLAN.md` secara menyeluruh. Kita akan membangun
> direktori kuliner personal Bandung Raya berdasarkan rencana ini.
> Jangan langsung membuat seluruh aplikasi. Mulai dari **Sprint 0
> saja**: audit file sumber `KULINERIKUY.txt`, inventarisasi seluruh
> entri, petakan ke sembilan kategori yang telah disepakati, pertahankan
> catatan asli, dan tandai semua data yang belum pasti. Jangan mengarang
> informasi, ulasan, alamat, koordinat, foto, atau status operasional.
> Buat deliverable Sprint 0 dan laporkan hasilnya menggunakan format
> laporan sprint di dokumen. Berhenti setelah Sprint 0 dan tunggu
> persetujuan saya sebelum melanjutkan ke Sprint 1.

---

## 14. Catatan akhir

Dokumen ini adalah rencana eksekusi awal, bukan izin bagi agent untuk
mengambil semua keputusan editorial sendiri. Tujuan utama agent adalah
mengurangi pekerjaan teknis dan administratif, sementara keputusan
tentang pengalaman, klasifikasi yang ambigu, identitas proyek, dan apa
yang layak dipublikasikan tetap berada di tangan pemilik proyek.

**Urutan prioritas:** kebenaran data → kemudahan menemukan tempat →
keterbacaan → estetika → fitur tambahan.


---

## Addendum 2026-12-18: keputusan pemilik proyek

Bagian ini ditambahkan setelah jawaban pemilik proyek pada Sprint 0. Isi di atas tidak diubah.

- Setiap listing publik wajib memiliki tautan Google Maps yang sudah diperiksa. Ini menggantikan status opsional untuk `mapsUrl` di bagian 5.1. Listing tanpa tautan terverifikasi tetap `needs_review`.
- Navigasi lokasi memakai area populer saja. Filter kecamatan tidak dibuat.
- Tanggal kunjungan tidak ditampilkan untuk sekarang.
- Catatan personal direncanakan untuk semua listing, tetapi ditulis setelah kunjungan ulang.
- Keputusan cakupan Sumedang ditunda. Nama publik belum diputuskan.
