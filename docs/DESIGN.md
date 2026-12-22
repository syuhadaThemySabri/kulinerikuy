# DESIGN.md: Arah Visual Direktori Kuliner Personal Bandung Raya

Dokumen ini menetapkan identitas visual, sistem warna, tipografi, ritme tata letak, dan standar aksesibilitas situs sebelum komponen penuh dibangun pada Sprint 3. Seluruh aturan di dokumen ini tunduk pada filter `antislop` (mode `DURING`).

## 1. Karakter dan Kepribadian Produk

- **Esensi:** Catatan meja makan Bandung yang jujur, hangat, dan tertata rapi.
- **Tujuh kata kunci pemilik proyek:**
  1. **Minimalis:** ruang kosong dipakai sebagai pemisah struktur, tanpa dekorasi tempelan atau tumpukan efek.
  2. **Homey:** latar kertas hangat (*unbleached paper*) dan tinta kopi sangrai, bukan putih klinis atau abu-abu dingin.
  3. **Open-minded:** tata letak inklusif yang merangkul warung tenda kaki lima hingga *roastery* modern dengan derajat kerapian yang setara.
  4. **Cheerful:** sentuhan aksen hangat kunyit madu dan terakota sambal yang segar tanpa terasa kekanak-kanakan atau silau.
  5. **Trustworthy:** kontras teks tingkat tinggi (WCAG AAA pada teks utama dan sekunder), pemisahan jelas antara fakta terverifikasi dan catatan sementara, tanpa rating palsu atau klaim hiperbolis.
  6. **Culinary & Appetizing:** palet diambil dari bahan kuliner Nusantara (kertas menu, kopi hitam, sambal terakota, daun kemangi, dan kunyit madu) yang membangkitkan selera makan secara alami.
- **Target pembaca:** lintas kalangan dan kelompok usia (mahasiswa, wisatawan keluarga, hingga pembaca lansia) yang membuka situs dari ponsel di jalan maupun dari layar laptop di rumah.

## 2. Design Read dan Tiga Dial

> Reading this as: personal culinary directory and editorial pocket guide for all-ages Bandung food seekers, in a warm minimalist print-menu visual language, dial `ENERGY 2 / RHYTHM 2 / MOTION 1`.

Dial: `ENERGY 2 / RHYTHM 2 / MOTION 1`

- **ENERGY 2 (Balanced):** sambutan hangat lewat tipografi judul serif lembut dan warna kertas kuliner, namun tetap tenang agar daftar tempat makan menjadi fokus utama.
- **RHYTHM 2 (Consistent with deliberate breaks):** daftar kategori dan listing memakai kisi (*grid*) yang konsisten serta mudah dipindai semua umur, diselingi variasi komposisi editorial (blok pengantar asimetris dan pita catatan kurasi) agar halaman tidak terasa seperti cetakan template seragam.
- **MOTION 1 (Calm, state feedback only):** hanya transisi umpan balik interaksi instan (`:hover`, `:focus-visible`, `:active`) tanpa animasi mengambang, tanpa *scroll-jacking*, dan patuh penuh pada `prefers-reduced-motion: reduce`.

## 3. Sistem Warna (Terverifikasi WCAG AA/AAA)

Palet dibatasi pada **2 warna kromatik inti + 1 aksen sorotan** ditambah warna netral hangat (sesuai `R-29`), serta mendukung **tema terang ("Meja Makan Siang")** dan **tema gelap ("Meja Kopi Malam")** dengan tombol pengalih yang berfungsi penuh (`R-21`, `R-34`).

### 3.1 Tema Terang (Default: Meja Makan Siang)

| Peran Token | Hex | Pasangan Latar/Teks | Rasio Kontras (`contrast-check.py`) | Alasan Satu Baris (`R-31`) |
|---|---|---|---|---|
| `--bg-canvas` | `#FBF7F0` | Teks `#231C16` | **15.74:1** (AAA) | Kertas hangat bebas silau agar nyaman dibaca lama oleh segala usia di bawah cahaya matahari. |
| `--bg-surface` | `#F3ECE0` | Teks `#231C16` | **14.32:1** (AAA) | Memisahkan blok pengantar dan kelompok informasi tanpa garis kotak yang ramai. |
| `--bg-card` | `#FFFDF9` | Teks `#231C16` | **16.55:1** (AAA) | Memberi bidang baca paling bersih untuk kartu tempat makan tanpa foto. |
| `--ink-primary` | `#231C16` | Di atas `#FBF7F0` | **15.74:1** (AAA) | Tinta kopi sangrai pekat menggantikan hitam murni supaya tegas namun tetap hangat (*homey*). |
| `--ink-secondary` | `#56493E` | Di atas `#FBF7F0` / `#F3ECE0` | **8.13:1** / **7.40:1** (AAA) | Metadata lokasi dan catatan tetap terbaca jelas oleh mata lansia, bukan abu-abu pudar. |
| `--brand-terracotta` (Inti 1) | `#B83B1D` | Teks `#FFFDF9` / di atas `#FBF7F0` | **5.61:1** / **5.34:1** (AA) | Merah-bata sambal yang membangkitkan selera makan, dikhususkan untuk aksi utama dan penanda fokus. |
| `--brand-terracotta-hover` | `#962E14` | Teks `#FFFDF9` | **7.66:1** (AAA) | Mempertegas perubahan kondisi saat tombol disentuh atau diarahkan kursor. |
| `--brand-kemangi` (Inti 2) | `#1E5B43` | Di atas `#E5F1EB` / `#FBF7F0` | **6.88:1** / **7.47:1** (AA/AAA) | Hijau daun kemangi yang segar dan dapat dipercaya untuk label kategori atau status lokasi terverifikasi. |
| `--accent-kunyit` (Aksen) | `#7A4300` | Di atas `#FBECC8` / `#FBF7F0` | **6.82:1** / **7.48:1** (AA/AAA) | Sorotan kuning-madu ceria khusus penanda editorial seperti ketersediaan cerita panjang. |
| `--border-interactive` | `#827263` | Di atas `#FBF7F0` / `#FFFDF9` | **4.33:1** / **4.56:1** (>3:1 UI) | Batas komponen interaktif dan kolom input melampaui standar kontras non-teks WCAG 1.4.11 (3:1). |
| `--border-subtle` | `#DED3C3` | Pemisah dekoratif non-interaktif | N/A (dekoratif) | Garis bagi tipis antar-elemen non-interaktif agar halaman tetap ringan dan rapi. |

### 3.2 Tema Gelap (Meja Kopi Malam)

| Peran Token | Hex | Pasangan Latar/Teks | Rasio Kontras (`contrast-check.py`) | Alasan Satu Baris (`R-31`) |
|---|---|---|---|---|
| `--bg-canvas` | `#191512` | Teks `#F5EFE6` | **15.87:1** (AAA) | Cokelat espresso pekat untuk pembaca malam hari tanpa kesan dingin ala aplikasi teknologi. |
| `--bg-card` | `#241E1A` | Teks `#F5EFE6` | **14.40:1** (AAA) | Bidang kartu malam yang terangkat halus di atas kanvas utama tanpa bayangan tebal. |
| `--ink-primary` | `#F5EFE6` | Di atas `#191512` | **15.87:1** (AAA) | Krem susu hangat yang menjaga keterbacaan tinggi tanpa menyilaukan mata di ruang gelap. |
| `--ink-secondary` | `#C9BCA9` | Di atas `#191512` / `#241E1A` | **9.72:1** / **8.82:1** (AAA) | Keterangan jalan dan area tetap tajam pada mode malam. |
| `--brand-terracotta` | `#F28466` | Teks `#191512` / di atas `#191512` | **7.14:1** (AAA) | Terakota hangat yang disesuaikan kecerahannya agar tombol utama tetap kontras di latar gelap. |
| `--brand-kemangi` | `#7AD3A8` | Di atas `#1E3329` / `#191512` | **7.50:1** / **10.12:1** (AAA) | Hijau kemangi muda di atas latar daun gelap untuk konsistensi penanda kategori/verifikasi. |
| `--accent-kunyit` | `#F5C469` | Di atas `#332610` / `#191512` | **9.11:1** / **11.22:1** (AAA) | Kuning madu hangat untuk sorotan cerita panjang pada mode malam. |
| `--border-interactive` | `#968778` | Di atas `#191512` / `#241E1A` | **5.21:1** / **4.73:1** (>3:1 UI) | Menjamin batas tombol, kartu tautan, dan input tetap terlihat tegas di layar redup. |

## 4. Tipografi dan Keterbacaan Lintas Usia (`R-06`, `R-31`)

Menggunakan paket font lokal *open-source* (OFL) melalui Fontsource agar situs **100% bebas permintaan jaringan pihak ketiga** (cepat di sinyal seluler dan tanpa biaya):

1. **Judul & Tajuk Editorial: `Fraunces Variable`** (fallback: `Georgia, 'Times New Roman', serif`)
   - *Alasan:* serif humanis berlekuk hangat seperti buku menu kedai klasik Bandung, memberi karakter kuliner yang akrab dan mudah dikenali walau nama situs diganti (`R-20`).
2. **Teks Isi, Navigasi, & Data Lokasi: `Plus Jakarta Sans Variable`** (fallback: `'Segoe UI', system-ui, -apple-system, sans-serif`)
   - *Alasan:* dirancang dengan bukaan huruf lebar (*open counters*) dan pembeda karakter yang jelas untuk Bahasa Indonesia, sehingga nama jalan dan catatan lokasi mudah dibaca oleh pengguna muda maupun orang tua.
3. **Skala Ukuran Responsif (`clamp()`):**
   - Teks isi dasar minimal `1rem` (16px) di ponsel hingga `1.0625rem` (17px) di desktop dengan `line-height: 1.65`, mendukung perbesaran teks hingga 200% tanpa terpotong (`antislop-human`).
   - Panjang baris baca dibatasi maksimal `65ch` agar mata tidak lelah mengikuti kalimat panjang.

## 5. Motif Identitas, Tata Letak Mobile, dan Komponen (`R-03`, `R-05`, `R-11`, `R-12`)

- **Motif Identitas ("Garis Buku Menu"):** pembatas bagian menggunakan garis ganda editorial tipis (garis utama `2px` dipadu garis halus `1px` berjarak `3px`) serta penomoran indeks tabular (`01`, `02`, dst.) pada daftar kategori, menggantikan ikon generik atau emoji dekoratif (`R-04`).
- **Radius Sudut Bertingkat (`R-11`):**
  - Kartu & panel: `10px` (ramah dan tidak kaku, namun tetap terasa seperti kartu catatan).
  - Tombol & kolom input: `8px` (jelas dibedakan dari kartu dan tidak membuat semua elemen berbentuk kapsul/pil).
  - Tag keterangan kecil: `4px` (tegas sebagai label informasi, bukan tombol).
- **Bayangan Hemat (`R-12`):** kartu duduk rata di atas kanvas dengan batas tegas `1px`; bayangan lembut hanya muncul pada kondisi interaktif atau elemen melayang agar hierarki tetap bersih.
- **Reflow Tiga Tahap (`antislop-layoutmobile`):**
  1. **Ponsel sempit (`< 640px`):** satu kolom penuh, ukuran sasaran sentuh minimal `44 x 44 px` dengan jarak antar-kontrol minimal `8px` hingga `12px`, navigasi ringkas tanpa menu hamburger tersembunyi tanpa label.
  2. **Tablet & ponsel lebar (`640px` s.d. `1023px`):** kisi 2 kolom proporsional agar kartu tidak melar berlebihan seperti satu kolom yang ditarik lebar.
  3. **Desktop (`>= 1024px`):** kontainer terpusat maksimal `72rem` (1152px) dengan kisi 3 kolom untuk daftar kategori/listing serta komposisi pengantar 2 kolom asimetris.
- **Kartu Tanpa Foto:** dirancang utuh sejak awal mengandalkan hierarki nama tempat, label kategori, dan petunjuk jalan, tanpa kotak gambar kosong atau ilustrasi tempelan (`R-22`, `R-38`).

## 6. Suara dan Gaya Bahasa (Voice Calibration dari `Review panjang.txt`)

Acuan utama gaya tulisan situs berasal dari sampel asli pemilik proyek di `Review panjang.txt` dan `KULINERIKUY.txt`, disaring dengan `antislop-copywriting`:

- **Sudut pandang orang pertama yang akrab:** gunakan sapaan percakapan sehari-hari (`gue` dan `lu`, kata sambung natural seperti `udah`, `ga`, `kalo`, `sampe`, `cobain`, `patokan`, `nyempil`, `tendaan`) layaknya memberi rekomendasi langsung ke teman yang mau main ke Bandung.
- **Jujur apa adanya, tanpa bahasa brosur:** hindari istilah kaku atau birokratis (seperti *boga bahari*, *kudapan*, *pemilik proyek*, *dalam antrean teks*, *naik tayang*, *sajian internasional*) maupun pujian berlebihan. Kalau data lokasi belum lengkap atau review panjang baru ada lima, sebutkan secara terus terang.
- **Tetap ramah dan jelas untuk semua umur:** kalimat percakapan tetap harus rapi tanda bacanya, mudah ditangkap maksudnya oleh pembaca muda maupun orang tua, serta tidak memakai singkatan yang membingungkan pada tombol navigasi dan label utama.
- **Variasi panjang kalimat & catatan kurung seperlunya:** kombinasikan kalimat pendek yang langsung ke poin dengan kalimat penjelas praktis, tanpa karakter em dash (`R-02`) dan tanpa pola klise AI (*"bukan sekadar X, melainkan Y"*).

