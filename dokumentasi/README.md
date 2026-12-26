# Folder Dokumentasi Foto & Review Panjang (Jajanin Bandung)

Setiap tempat makan di `src/content/places/` otomatis punya satu folder khusus di sini dengan nama sesuai slug tempatnya (misalnya `dokumentasi/bakmi-aseu/`).

## Struktur per Tempat
- `foto/` — taruh foto makanan atau foto tempat (`.webp`, `.jpg`, `.png`, disarankan < 300 KB). Saat skrip sinkronisasi berjalan, foto otomatis ikut disalin ke `public/images/places/<slug>/`.
- `review.md` — tempat menulis atau mengedit review panjang khusus tempat tersebut.

## Pembuatan Folder Otomatis (Responsif)
Folder baru otomatis dibuat segera setelah kamu menambahkan tempat baru lewat salah satu cara berikut:
1. Menjalankan watcher otomatis: `npm run watch:folders` (tetap menyala di terminal sambil kamu mengedit Excel atau menambah file di `src/content/places/`).
2. Menjalankan sinkronisasi Excel: `npm run sync:excel`.
3. Menjalankan `npm run sync:folders`, `npm run dev`, atau `npm run build`.
