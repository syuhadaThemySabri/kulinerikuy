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

## 3. Sistem Warna (Terverifikasi WCAG AA/AAA — Diperbarui `D-026`)

Palet menggunakan **Hero Teal** dengan pasangan warna **pastel seafoam/mint** dan **pastel peach** (sesuai `R-29` & `D-026`), serta mendukung **tema terang ("Mode Siang")** dan **tema gelap ("Mode Malam")** dengan tombol pengalih yang berfungsi penuh (`R-21`, `R-34`). Seluruh 23 pasangan warna terverifikasi lulus WCAG AA/AAA.

### 3.1 Tema Terang (Default: Mode Siang — Hero Teal + Pastel)

| Peran Token | Hex | Pasangan Latar/Teks | Rasio Kontras | Alasan Satu Baris (`R-31`) |
|---|---|---|---|---|
| `--bg-canvas` | `#F4FAF9` | Teks `#122B2B` | **14.14:1** (AAA) | Pastel seafoam sangat lembut agar segar, terang, dan nyaman dibaca semua umur. |
| `--bg-surface` | `#E4F2F0` | Teks `#122B2B` | **12.98:1** (AAA) | Pastel mint-teal untuk memisahkan header, panel filter, dan blok status tanpa garis ramai. |
| `--bg-card` | `#FFFFFF` | Teks `#122B2B` | **14.93:1** (AAA) | Bidang kartu bersih di atas kanvas pastel agar kartu tanpa foto tetap tajam. |
| `--ink-primary` | `#122B2B` | Di atas `#F4FAF9` | **14.14:1** (AAA) | Tinta deep slate-teal yang menyatu dengan hero teal dan tidak sekaku hitam murni. |
| `--ink-secondary` | `#3A5454` | Di atas `#F4FAF9` / `#E4F2F0` | **7.72:1** / **7.09:1** (AAA) | Metadata lokasi dan catatan tetap tajam bagi pembaca muda hingga lansia. |
| `--brand-terracotta` (Hero Teal) | `#0D7377` | Teks `#FFFFFF` / di atas `#F4FAF9` | **5.62:1** / **5.32:1** (AA) | Warna utama Teal sebagai identitas visual Jajanin Bandung untuk tombol utama & fokus. |
| `--brand-terracotta-hover` | `#09575A` | Teks `#FFFFFF` | **8.32:1** (AAA) | Mempertegas perubahan kondisi saat tombol diarahkan kursor atau disentuh. |
| `--brand-kemangi` (Pastel Mint) | `#0B5C5F` | Di atas `#D6EFEA` | **6.42:1** (AA) | Lencana kategori dan status lokasi terverifikasi yang serasi dengan Hero Teal. |
| `--accent-kunyit` (Pastel Peach) | `#9A3412` | Di atas `#FDECE4` | **6.37:1** (AA) | Aksen pastel peach hangat sebagai pelengkap kuliner yang ceria untuk penanda review panjang. |
| `--border-interactive` | `#537373` | Di atas `#E4F2F0` / `#FFFFFF` | **4.49:1** / **5.16:1** (>3:1 UI) | Batas komponen interaktif dan input melampaui standar kontras WCAG 1.4.11 (3:1). |
| `--border-subtle` | `#C7DFDC` | Pemisah dekoratif non-interaktif | N/A (dekoratif) | Garis bagi pastel tipis agar halaman tetap ringan dan rapi. |

### 3.2 Tema Gelap (Mode Malam — Deep Ocean Teal + Pastel Lembut)

| Peran Token | Hex | Pasangan Latar/Teks | Rasio Kontras | Alasan Satu Baris (`R-31`) |
|---|---|---|---|---|
| `--bg-canvas` | `#0F1D1E` | Teks `#EDF7F6` | **15.83:1** (AAA) | Deep ocean teal pekat yang tenang di mata untuk pembaca malam hari. |
| `--bg-surface` | `#16292B` | Teks `#EDF7F6` | **13.88:1** (AAA) | Panel header dan filter yang terangkat halus di atas kanvas malam. |
| `--bg-card` | `#1B3133` | Teks `#EDF7F6` | **12.54:1** (AAA) | Bidang kartu malam yang jelas tanpa bayangan berlebihan. |
| `--ink-primary` | `#EDF7F6` | Di atas `#0F1D1E` | **15.83:1** (AAA) | Putih pastel seafoam yang lembut namun tetap tajam. |
| `--ink-secondary` | `#B4CECC` | Di atas `#0F1D1E` / `#1B3133` | **10.41:1** / **8.24:1** (AAA) | Keterangan alamat dan catatan tetap mudah terbaca di layar redup. |
| `--brand-terracotta` (Hero Aqua) | `#5DD3CF` | Teks `#0D1E1F` / di atas `#0F1D1E` | **9.56:1** / **9.62:1** (AAA) | Pastel aqua-teal bercahaya lembut untuk tombol utama dan tautan di mode malam. |
| `--brand-kemangi` (Pastel Mint) | `#8BE8DC` | Di atas `#163B3A` | **8.53:1** (AAA) | Lencana kategori dan verifikasi lokasi yang serasi di latar gelap. |
| `--accent-kunyit` (Pastel Peach) | `#F9B99F` | Di atas `#3B241E` | **8.56:1** (AAA) | Pastel peach lembut untuk sorotan review panjang dan indikator fokus di mode malam. |
| `--border-interactive` | `#739A9B` | Di atas `#16292B` / `#1B3133` | **4.92:1** / **4.45:1** (>3:1 UI) | Menjamin batas tombol, kartu, dan input tetap jelas di mode malam. |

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

