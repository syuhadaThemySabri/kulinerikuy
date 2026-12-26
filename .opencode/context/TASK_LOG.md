# TASK_LOG

## 2026-12-18: Sprint 0, audit sumber dan inventaris
Aksi selesai:
- Membaca `PROJECT_PLAN_DIREKTORI_KULINER_BANDUNG_RAYA.md` dan `KULINERIKUY.txt` penuh.
- Menyalin sumber ke `data/source/KULINERIKUY.txt` (hash SHA-256 sama dengan root) dan rencana ke `docs/PROJECT_PLAN.md`.
- Menulis `scripts/sprint0_build_inventory.py`, menjalankannya, lalu `scripts/sprint0_verify_inventory.py` (hasil: 72 entri, rawLine cocok dengan sumber, 72 slug unik, kategori valid, OK).
- Menulis `docs/DATA_AUDIT.md` dan `docs/OPEN_QUESTIONS.md`.
- Menulis keempat file di `.opencode/context/`.
File dibuat: lihat `PROJECT_STATE.md` bagian Struktur.
Belum dilakukan: commit, push, apa pun dari Sprint 1.
Sisa pekerjaan: menunggu persetujuan Sprint 0 dan jawaban pertanyaan terbuka.

## 2026-12-18 (lanjutan): Jawaban pemilik atas pertanyaan Sprint 0
Aksi selesai:
- Mencatat jawaban pemilik di `DECISIONS.md` (D-007 sampai D-012).
- Memperbarui `scripts/sprint0_build_inventory.py` dan `scripts/sprint0_verify_inventory.py`: 14 kategori `owner_confirmed`, `visited: true` untuk 72 entri, `foodTypes` untuk Sambal Mangga, `longReview: text_pending` untuk Mie 123, Tsukamie Noodle Bar, Mie Baso Bintang Avon.
- Membangun ulang inventaris. Verifikasi: 72 entri, semua punya kategori, hasil OK. Hitungan kategori: mie-miean 22, bakso-baso-tahu 6, sate-satean 3, soto-sop 4, nasi-teman 7, jajanan-cemilan 4, western-mancanegara 2, roti-kue-pastry 8, kopi-teh 16.
- Memperbarui `docs/DATA_AUDIT.md`, menulis ulang `docs/OPEN_QUESTIONS.md`, menambah addendum di `docs/PROJECT_PLAN.md`.
Belum dilakukan: commit dan push perubahan ini (menunggu izin).
Sisa pekerjaan: lihat `docs/OPEN_QUESTIONS.md` bagian Masih terbuka.

## 2026-12-18 (sesi 2): Putaran 2 jawaban pemilik, tambah 2 entri, usulan area, commit & push
Aksi selesai:
- Memulihkan konteks dari `.opencode/context/` dan memeriksa perubahan parsial di `scripts/sprint0_build_inventory.py`.
- Menyelesaikan pembaruan `scripts/sprint0_build_inventory.py` dan `scripts/sprint0_verify_inventory.py`: menambah Bakmi Aseu dan Mie Baso Pangsit Miskam (total 74 entri, 5 `longReview: text_pending`), menambahkan `proposedArea` (70 entri), `areaNote` (7 entri), dan kolom kosong `mapsUrl`, serta mencatat konfirmasi multi-cabang Bolen dan nama produk Taiyaki/Bungeoppang.
- Menjalankan build & verifikasi inventaris (`python scripts/sprint0_build_inventory.py` dan `python scripts/sprint0_verify_inventory.py`): hasil OK (72 sumber + 2 tambahan = 74 entri, 74 slug unik, 5 ulasan panjang pending, tidak ada `mapsUrl` tebakan).
- Memperbarui `docs/DATA_AUDIT.md`, `docs/OPEN_QUESTIONS.md`, dan `.opencode/context/` (DECISIONS D-013 s.d. D-016, PROJECT_STATE, TASK_LOG, HANDOFF).
- Siap commit lokal dan push ke `origin/main` sesuai izin pemilik.
Sisa pekerjaan: menunggu persetujuan pemilik untuk memulai Sprint 1.

## 2026-12-18 (penutup Sprint 0): Persetujuan Sprint 0 dan jeda sebelum Sprint 1
Aksi selesai:
- Mencatat persetujuan resmi Sprint 0 dan status jeda sebelum Sprint 1 di `PROJECT_STATE.md` dan `HANDOFF.md`.
- Belum melakukan commit baru untuk catatan jeda ini dan belum memulai Sprint 1.

## 2026-12-22: Sprint 1, arah desain awal, perbaikan typo addendum, dan push ke GitHub
Aksi selesai:
- Merapikan typo pemotongan baris `` `needs_review` `` pada addendum `docs/PROJECT_PLAN.md`.
- Memverifikasi dan mengunci keputusan D-017 di `DECISIONS.md` serta `docs/OPEN_QUESTIONS.md` bahwa `bolen-lilit-yogya` dan `bolen-kartika-sari` tetap menjadi dua listing entitas berbeda di kategori `roti-kue-pastry`.
- Menyusun `docs/DESIGN.md` (D-018) sesuai arahan pemilik (`minimalis, homey, open-minded, cheerful, trustworthy, culinary, appetizing`, ramah semua usia) beserta verifikasi rasio kontras WCAG AA/AAA memakai `contrast-check.py` untuk tema terang dan gelap serta penetapan dial `ENERGY 2 / RHYTHM 2 / MOTION 1`.
- Membangun fondasi Astro (`package.json`, `package-lock.json`, `astro.config.mjs` dengan `base: '/kulinerikuy'`, `tsconfig.json`, `src/content.config.ts`, `src/data/`, `src/styles/global.css`, `src/layouts/BaseLayout.astro`, `src/components/`, `src/pages/index.astro`, `src/pages/404.astro`, `public/favicon.svg`), workflow `.github/workflows/deploy.yml` (`withastro/action@v6` + `actions/deploy-pages@v4`), dan memperbarui `README.md`.
- Menjalankan `npm run verify:inventory` (OK), `npm run build` (`astro check && astro build`: 0 error, 0 warning), dan verifikasi klik penuh di peramban (`1280x800`, `768x900`, `375x812`, tema terang/gelap, fokus keyboard, menu mobile + Escape, serta halaman 404).
- Memperbarui `.opencode/context/`, melakukan commit, dan push ke `origin/main`.
Sisa pekerjaan: menunggu tinjauan pemilik atas hasil Sprint 1 dan `docs/DESIGN.md` sebelum memulai Sprint 2 (skema data multi-cabang dan migrasi 74 entri).

## 2026-12-22 (lanjutan): Kalibrasi gaya bahasa Review panjang.txt dan Sprint 2 (skema + migrasi 74 tempat)
Aksi selesai:
- Membaca `Review panjang.txt` dan mengarsipkan salinan utuhnya ke `data/source/REVIEW_PANJANG.txt` (SHA-256 terverifikasi identik).
- Menambahkan panduan kalibrasi suara (bagian 6) ke `docs/DESIGN.md` (`D-019`) dan menulis ulang seluruh teks antarmuka (`src/data/site.ts`, `src/data/categories.ts`, `src/components/SiteHeader.astro`, `src/components/SiteFooter.astro`, `src/pages/index.astro`, `src/pages/404.astro`) memakai gaya percakapan santai pemilik proyek dengan saringan `antislop-copywriting`.
- Menyelesaikan skema data Sprint 2 (`D-020`): membuat `src/data/tags.ts`, `src/data/schemas.ts`, `src/content.config.ts`, dan `src/data/validatePlaces.ts` dengan dukungan multi-cabang `mapsLinks`, `reference('places')` untuk `stories`, serta blokir build jika listing `published` belum memiliki `mapsLinks` terverifikasi (`D-009`).
- Menulis dan menjalankan `scripts/sprint2_migrate_places.py` untuk memigrasikan 74 entri ke `src/content/places/*.md` (termasuk catatan lokasi pemilik dari `Review panjang.txt` untuk `bakmi-aseu` dan `mie-baso-pangsit-miskam` serta status `longReviewStatus: available_unformatted` pada 5 tempat).
- Menulis dan menjalankan `scripts/sprint2_verify_migration.mjs` (`npm run verify:migration` -> OK), `npm run verify:inventory` (OK), `npm run build` (`0 errors, 0 warnings, 0 hints`), serta uji klik peramban pada 3 ukuran layar dan halaman 404.
- Memperbarui `README.md`, `docs/OPEN_QUESTIONS.md`, dan `.opencode/context/`, lalu commit serta push ke `origin/main`.
Sisa pekerjaan: menunggu persetujuan pemilik untuk memulai Sprint 3 (sistem desain dan komponen UI direktori).

## 2026-12-22 (lanjutan 2): Sprint 3 (sistem desain, komponen UI reusable, dan katalog komponen)
Aksi selesai:
- Mencatat keputusan `D-021` di `DECISIONS.md` dan memperbarui `docs/OPEN_QUESTIONS.md` (gaya bahasa baru disetujui, pengisian `mapsLinks` boleh ditahan selama pembangunan Sprint 3-7, serta kisaran harga dan skor pribadi `x/5` tetap dimuat sebagai opini pribadi di artikel cerita Sprint 6).
- Memperluas token spacing dan kontrol form di `src/styles/global.css` serta memverifikasi rasio kontras batas interaktif di atas permukaan panel filter (`3.94:1` terang, `4.89:1` gelap; lulus WCAG 1.4.11 >= `3.0:1`).
- Membangun 6 komponen reusable Sprint 3 di `src/components/`: `TagBadge.astro`, `LocationMeta.astro` (mendukung multi-cabang `D-014`), `PlaceCard.astro` (utuh tanpa ketergantungan foto + variasi hierarki cerita panjang + indeks pencarian tag), `CategoryCard.astro`, `SearchFilterBar.astro` (pencarian teks + filter kategori + filter area + reset + `aria-live`), dan `StateNotice.astro` (`empty`, `loading`, `error`).
- Memfaktor ulang `src/pages/index.astro` dan `src/pages/404.astro` untuk memakai komponen reusable tanpa duplikasi markup, serta menambahkan halaman katalog uji komponen `src/pages/komponen.astro` (`noindex`) dengan penanda jujur `[CONTOH TAMPILAN]`.
- Menjalankan `npm run verify:migration` (OK), `npm run build` (`0 errors, 0 warnings, 0 hints` pada 21 file), serta verifikasi klik penuh di peramban (`1280x800`, `768x900`, `375x812`, tema terang/gelap, fokus keyboard, pencarian/filter/reset).
- Memperbarui dokumentasi dan `.opencode/context/`, melakukan commit, dan push ke `origin/main`.
Sisa pekerjaan: menunggu persetujuan pemilik untuk memulai Sprint 4 (homepage lengkap dan halaman direktori semua listing `published`).


## 2026-12-22 (lanjutan 3): Workbook Excel Maps & Sprint 4 (Homepage penuh dan Direktori utama)
Aksi selesai:
- Membuat generator `scripts/export_maps_workbook.py` (tanpa dependensi eksternal) dan menghasilkan `data/kuliner_bandung_maps_crosscheck.xlsx` (3 sheet: `Daftar Tempat` 74 entri + slot siap isi hingga baris 500, `Cabang Tambahan` 7 starter multi-cabang + slot hingga baris 300, serta `Ringkasan & Panduan` dengan dasbor rumus otomatis dan tabel referensi dropdown).
- Memperluas `src/components/SearchFilterBar.astro` untuk mendukung pembacaan & sinkronisasi URL query (`?q=...`, `?kategori=...`, `?area=...`) lewat `syncUrl`, custom event `bfg:filter-change`, dan penanganan state saat 0 listing `published`.
- Membangun halaman Direktori utama `src/pages/direktori.astro` (`/kulinerikuy/direktori/`) yang hanya merender listing `published` & `visited: true`, filter kategori, filter area populer dinamis (hanya muncul saat data `area` terverifikasi tersedia), tombol reset, dan empty state jujur ketika belum ada listing `published`.
- Menyempurnakan Homepage `src/pages/index.astro` dengan kolom pencarian langsung ke `/direktori/?q=...`, 9 kartu kategori tertaut ke `/direktori/?kategori=...`, serta blok tempat pilihan yang otomatis tampil hanya jika sudah ada listing `published`.
- Menambahkan tautan navigasi `Direktori` di `SiteHeader.astro`, `SiteFooter.astro`, dan `404.astro`.
- Menjalankan `npm run verify:migration` (OK), `npm run build` (`0 errors, 0 warnings, 0 hints` pada 22 file), pemeriksaan HTML statis (0 em dash, 0 kebocoran `needs_review`, landmark & label lengkap), dan probe `astro preview` (HTTP 200 pada seluruh rute).
- Memperbarui `README.md` dan `.opencode/context/`, lalu commit serta push ke `origin/main`.
Sisa pekerjaan: menunggu persetujuan pemilik untuk memulai Sprint 5 (halaman detail `/tempat/[slug]/`, lokasi terverifikasi vs belum terverifikasi, multi-cabang, dan halaman kategori `/kategori/[id]/`).


## 2026-12-22 (lanjutan 4): Perbaikan top bar 1 baris & Sprint 5 (Detail listing, lokasi, dan kategori)
Aksi selesai:
- Memperbaiki bug top bar di `src/components/SiteHeader.astro` (`7cc814c`) dengan lebar tetap pada `.theme-toggle` (`min-width: 8.75rem`), `flex-wrap: nowrap` pada desktop (`>= 64rem`), dan jarak navigasi seimbang agar top bar tetap 1 baris di Mode Siang maupun Mode Malam.
- Memperluas `src/components/LocationMeta.astro` untuk mendukung `cityOrRegency`, lencana status lokasi (`verified` / `partially_verified` / `unverified`), tampilan patokan awal berdampingan dengan alamat terverifikasi, penanganan multi-cabang eksplisit, dan catatan jujur bahwa verifikasi lokasi bukan jaminan jam buka/operasional hari ini.
- Membangun halaman kategori `src/pages/kategori/[id].astro` untuk seluruh 9 kategori dengan breadcrumb, deskripsi cakupan, jumlah listing tayang vs catatan, empty state jujur, dan navigasi pindah ke 8 kategori lain.
- Membangun halaman detail listing `src/pages/tempat/[slug].astro` khusus untuk listing `published` & `visited: true` dengan tata letak 2 kolom seimbang di desktop dan 1 kolom nyaman di ponsel, catatan personal/singkat tanpa memaksakan kelengkapan foto, kartu lokasi & Google Maps, serta navigasi ke maksimal 3 tempat lain dalam kategori yang sama.
- Menghubungkan tautan kartu kategori di `src/pages/index.astro` ke `/kategori/[id]/` serta `detailHref` ke `/tempat/[slug]/` di `index.astro` dan `direktori.astro`.
- Menjalankan `npm run verify:migration` (OK), `npm run build` (`0 errors, 0 warnings, 0 hints` pada 24 file; 13 halaman statis), serta pemeriksaan HTML statis & probe `astro preview` (HTTP 200 pada seluruh 13 rute).
- Memperbarui `README.md` dan `.opencode/context/`, lalu commit serta push ke `origin/main`.
Sisa pekerjaan: menunggu persetujuan pemilik untuk memulai Sprint 6 (halaman daftar & detail cerita panjang `/cerita/` dari 5 ulasan di `data/source/REVIEW_PANJANG.txt`).


## 2026-12-22 (lanjutan 5): Sprint 6 (Cerita & ulasan panjang + VerdictStrip Rating & Repeat Order)
Aksi selesai:
- Mencatat keputusan `D-022` di `DECISIONS.md` untuk menambahkan penilaian pribadi opsional (`personalRating` 1-5 dan `wouldRevisit` Ya/Tidak) bergaya ringkas seperti Female Daily di bagian bawah kartu dan halaman detail.
- Menambahkan field opsional `personalRating` dan `wouldRevisit` di `src/data/schemas.ts`, membuat komponen `src/components/VerdictStrip.astro`, dan memasangnya di `PlaceCard.astro`, `src/pages/tempat/[slug].astro`, `src/pages/direktori.astro`, `src/pages/kategori/[id].astro`, `src/pages/index.astro`, serta contoh tampilan di `src/pages/komponen.astro`.
- Memformat 5 ulasan panjang asli dari `data/source/REVIEW_PANJANG.txt` ke `src/content/stories/` (`mie-123.md`, `bakmi-aseu.md`, `tsukamie-noodle-bar.md`, `mie-baso-pangsit-miskam.md`, `mie-baso-bintang-avon.md`) tanpa mengarang fakta baru, serta menautkan `storySlug`, `longReviewStatus: "published"`, dan `personalRating` eksplisit pada 5 file `src/content/places/*.md` terkait.
- Membangun halaman daftar cerita `src/pages/cerita/index.astro` (`/kulinerikuy/cerita/`) dan halaman detail cerita `src/pages/cerita/[slug].astro` (`/kulinerikuy/cerita/<slug>/`), memperbarui navigasi `Cerita` di `SiteHeader.astro` (4 item utama agar tetap 1 baris di desktop pada kedua tema) dan `SiteFooter.astro`, serta menambahkan seksi pratinjau cerita di `src/pages/index.astro`.
- Menjalankan `npm run verify:migration` (OK), `npm run build` (`0 errors, 0 warnings, 0 hints` pada 27 file; 19 halaman statis), serta verifikasi HTML statis & probe `astro preview` (HTTP 200 pada seluruh 19 rute).
- File `data/kuliner_bandung_maps_crosscheck.xlsx` tidak ditimpa karena sedang diisi pemilik proyek.
Sisa pekerjaan: menunggu persetujuan pemilik untuk memulai Sprint 7 (poles pengalaman, SEO dasar, Open Graph, sitemap/robots.txt, audit aksesibilitas & performa).


## 2026-12-22 (lanjutan 6): Diagnosis GitHub Pages & Sprint 7 (Halaman Tentang, SEO/OG, Sitemap, Audit menyeluruh)
Aksi selesai:
- Mendiagnosis penyebab notifikasi gagal di GitHub Mobile melalui GitHub Actions API: workflow Astro `.github/workflows/deploy.yml` berhasil penuh (`success`), sedangkan yang gagal adalah workflow Jekyll bawaan (`dynamic/pages/pages-build-deployment`) karena Settings > Pages > Source masih di mode `Deploy from a branch`. Menambahkan `public/.nojekyll` dan menyiapkan instruksi 1-klik pindah ke `GitHub Actions` di Settings > Pages.
- Membangun halaman informasi `src/pages/tentang.astro` (`/kulinerikuy/tentang/`) yang menjelaskan prinsip kurasi, cakupan wilayah, cara membaca status lokasi (`verified` / `partially_verified` / `unverified`), dan arti penilaian pribadi (`Rating pribadi` & `Dateng lagi?`), lalu menautkannya di `SiteHeader.astro` (`Tentang`) dan `SiteFooter.astro`.
- Melengkapi metadata SEO & sosial di `src/layouts/BaseLayout.astro` (`og:site_name`, `og:locale`, `og:type` dinamis termasuk `article` di cerita, Twitter Card, dan `theme-color` terang/gelap).
- Menambahkan `src/pages/sitemap.xml.ts` (menghasilkan 18 URL publik tanpa `noindex`) dan `public/robots.txt`.
- Membuat dan menjalankan skrip audit `scripts/sprint7_audit.mjs` (`npm run audit:site`) bersama `npm run verify:migration` dan `npm run build`: 0 error/warning pada 30 file, 20 halaman HTML valid, 467 tautan/aset internal utuh, 0 broken link, 0 em dash, dan HTTP 200 pada seluruh rute baru di `astro preview`.
Sisa pekerjaan: menunggu pemilik mengganti Source GitHub Pages ke `GitHub Actions` dan mencicil pengisian `data/kuliner_bandung_maps_crosscheck.xlsx` untuk masuk ke tahap sinkronisasi data & peluncuran Sprint 8.


## 2026-12-23: Sinkronisasi Excel -> 68 tempat resmi tayang (published)
Aksi selesai:
- Memeriksa isian pemilik di `data/kuliner_bandung_maps_crosscheck.xlsx`: 68 URL Google Maps valid & unik, 6 tempat masih kosong sementara, dan 8 koreksi nama usaha.
- Membuat `scripts/sync_from_excel.py` (`npm run sync:excel`) dan `scripts/verify_places.mjs` (`npm run verify:places`) tanpa dependensi eksternal.
- Menjalankan `npm run sync:excel` dan `npm run verify:places`: 68 tempat menjadi `locationStatus: "verified"` & `contentStatus: "published"`, 8 nama usaha dikoreksi, 6 tempat kosong (`lomie-telkom`, `mie-baso-pangsit-miskam`, `baso-tahu-pak-ade`, `d-okeh`, `reds-dipo-seafood`, `taiyaki-bungeoppang`) tetap di `needs_review`, dan `area` dibiarkan kosong sesuai arahan pemilik untuk ditelusuri dari link Maps pada langkah berikutnya.
- Menjalankan `npm run build` dan `npm run audit:site`: 88 halaman HTML terbangun (termasuk 68 halaman `/tempat/<slug>/`), 2.519 tautan/aset internal utuh, 86 URL di `sitemap.xml`, 0 error, 0 em dash, 0 broken link.
Sisa pekerjaan: menelusuri link Google Maps 68 tempat untuk mengisi `area` populer yang akurat, lalu melengkapi data opsional (cabang tambahan, rating/repeat order, 6 tempat kosong, nama publik final).


## 2026-12-23 (lanjutan): Penelusuran 68 tautan Google Maps -> 16 area populer & wilayah (cityOrRegency)
Aksi selesai:
- Menelusuri redirect dan koordinat seluruh 68 tautan Google Maps yang diisi pemilik serta reverse-geocode alamat (jalan, kelurahan, kota/kabupaten) via OpenStreetMap Nominatim.
- Menemukan dan menyelaraskan beberapa perbedaan antara catatan awal dan titik Google Maps aktual (mis. `ojiisan-ramen` di Antapani, `wheels-coffee-roastery` & `tsukamie-noodle-bar` & `bolen-kartika-sari` di Dago, `kopi-toko-djawa` & `bolen-lilit-yogya` di Cihapit & Riau, `batagor-h-isan` di Lengkong & Burangrang, serta wilayah Kabupaten Bandung untuk `mie-ayam-tulus` & `warung-perkedel-ibu-kokom` dan Kabupaten Bandung Barat untuk `batagor-abrag-stone`).
- Membuat dan menjalankan `scripts/apply_resolved_areas.py` untuk mengisi `area` (16 area populer Bandung Raya) dan `cityOrRegency` pada seluruh 68 tempat `published`, sehingga dropdown filter **Area Populer** di `/direktori/` resmi aktif.
- Menjalankan `npm run verify:places`, `npm run build`, dan `npm run audit:site`: 88 halaman HTML valid, 0 error, 0 broken link, lalu commit & push ke `origin/main`.
Sisa pekerjaan: keputusan akhir peluncuran Sprint 8 (nama publik final, 6 tempat tersisa, cabang tambahan, dan cicil rating/repeat order).


## 2026-12-23 (lanjutan 2): Keputusan D-023 — Titik Google Maps sebagai acuan tunggal lokasi publik
Aksi selesai:
- Mencatat keputusan `D-023` di `DECISIONS.md`: untuk seluruh listing `published`, alamat publik (`addressText`) diambil langsung dari titik Google Maps pemilik dan tidak lagi menampilkan catatan mentah `.txt` (`locationNoteRaw`) yang sebagian sudah usang/tutup (seperti Batagor H. Isan Tubagus Ismail).
- Memperbarui `LocationMeta.astro` (menghapus tampilan `Catatan patokan awal` saat `addressText` sudah ada dan memperjelas keterangan multi-cabang bahwa link Maps mengarah ke cabang yang benar-benar didatangi langsung), `PlaceCard.astro` (indeks pencarian menggunakan `addressText ?? locationNoteRaw`), dan `src/pages/cerita/[slug].astro`.
- Mengisi `addressText` dan `district` pada seluruh 68 file `src/content/places/*.md` melalui `scripts/apply_resolved_areas.py`, memverifikasi `npm run verify:places`, `npm run build`, dan `npm run audit:site`, lalu commit & push ke `origin/main`.


## 2026-12-26: Keputusan D-024 — Hapus 3 listing dan tayangkan 3 listing tersisa (71/71 published)
Aksi selesai:
- Menghapus `src/content/places/d-okeh.md`, `reds-dipo-seafood.md`, dan `taiyaki-bungeoppang.md` atas arahan pemilik (sumber mentah `data/source/KULINERIKUY.txt` tetap utuh).
- Menambahkan field pengecualian `allowPublishWithoutMaps` pada `src/data/schemas.ts` dan `scripts/sync_from_excel.py`, lalu menayangkan `lomie-telkom` (Gasibu), `mie-baso-pangsit-miskam` (Lengkong & Burangrang), dan `baso-tahu-pak-ade` (`Baso Tahu Abah`, Cihapit & Riau) dengan patokan lokasi dari catatan awal serta status jujur `locationStatus: "unverified"`.
- Memperbarui `scripts/verify_places.mjs` (minimal 71 file aktif), lalu menjalankan `npm run verify:places`, `npm run build`, dan `npm run audit:site`: 71/71 listing `published`, 91 halaman HTML terbangun, 0 error, 0 broken link, lalu commit & push ke `origin/main`.


## 2026-12-26 (lanjutan): Identitas resmi "Jajanin Bandung" (D-025) & Palet Hero Teal + Pastel (D-026)
Aksi selesai:
- Mengganti nama publik situs dari `Bandung Food Guide` menjadi **Jajanin Bandung** (`isTemporaryTitle: false`) di `src/data/site.ts`, `package.json`, `public/favicon.svg` (inisial `J`), dan `README.md`.
- Merancang dan memverifikasi palet baru **Hero Teal (`#0D7377`) + Pastel Seafoam (`#F4FAF9`, `#E4F2F0`, `#D6EFEA`) + Pastel Peach (`#FDECE4`/`#9A3412`)** untuk Mode Siang serta **Deep Ocean Teal (`#0F1D1E`, `#16292B`, `#1B3133`) + Pastel Aqua (`#5DD3CF`, `#8BE8DC`) + Pastel Peach (`#F9B99F`)** untuk Mode Malam (23/23 pasangan kontras lulus WCAG AA/AAA).
- Menerapkan palet baru di `src/styles/global.css`, `src/layouts/BaseLayout.astro` (`theme-color`), `public/favicon.svg`, dan memperbarui `docs/DESIGN.md`.
- Menjalankan `npm run verify:places`, `npm run build`, dan `npm run audit:site`: 91 halaman HTML valid, 0 error, 0 broken link, lalu commit & push ke `origin/main`.


## 2026-12-26 (lanjutan 2): Folder dokumentasi per tempat yang responsif (`dokumentasi/<slug>/`)
Aksi selesai:
- Membuat `scripts/sync_place_folders.mjs` (`npm run sync:folders`, cross-platform Node.js untuk Windows & GitHub Actions) untuk membuat folder khusus `dokumentasi/<slug>/foto/` dan `dokumentasi/<slug>/review.md` bagi seluruh 71 tempat aktif (termasuk salinan awal 5 cerita yang sudah ada, template untuk 66 tempat lainnya, tanpa menimpa editan pemilik, serta auto-copy foto ke `public/images/places/<slug>/`).
- Membuat watcher real-time `scripts/watch_place_folders.mjs` (`npm run watch:folders`) yang memantau `src/content/places/` dan `data/kuliner_bandung_maps_crosscheck.xlsx` agar folder baru langsung dibuat sesaat setelah tempat baru ditambahkan.
- Meningkatkan `scripts/sync_from_excel.py` untuk mendukung penambahan tempat baru (auto-slug) sekaligus otomatis memanggil `sync_place_folders.mjs`, serta mengaitkan `predev` & `prebuild` di `package.json`.
- Memverifikasi `npm run sync:folders`, `npm run verify:places`, `npm run build`, dan `npm run audit:site` lalu commit & push ke `origin/main`.
