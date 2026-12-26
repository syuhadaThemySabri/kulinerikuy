/**
 * Buat dan sinkronkan folder dokumentasi khusus untuk setiap tempat di src/content/places/*.md.
 * Cross-platform (Node.js standar, jalan di Windows lokal maupun Ubuntu GitHub Actions).
 *
 * Struktur per tempat:
 *   dokumentasi/
 *     <slug-tempat>/
 *       foto/       -> tempat menaruh foto makanan & suasana (.jpg, .jpeg, .png, .webp, .avif)
 *       review.md   -> draf / naskah review panjang khusus tempat ini
 *
 * Jalankan: npm run sync:folders
 */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, '..');
const PLACES_DIR = path.join(ROOT, 'src', 'content', 'places');
const STORIES_DIR = path.join(ROOT, 'src', 'content', 'stories');
const DOCS_MEDIA_DIR = path.join(ROOT, 'dokumentasi');
const PUBLIC_PLACES_IMG_DIR = path.join(ROOT, 'public', 'images', 'places');

const IMAGE_EXTS = new Set(['.jpg', '.jpeg', '.png', '.webp', '.avif']);

function extractField(text, key) {
  const m = text.match(new RegExp(`^${key}:\\s*"([^"]*)"`, 'm'));
  return m ? m[1] : '';
}

function buildReviewTemplate(slug, name, category) {
  return `---
placeId: ${JSON.stringify(slug)}
title: ${JSON.stringify(`${name}: Catatan Review Panjang`)}
summary: ""
status: "draft"
personalRating: null
wouldRevisit: null
priceRangeNote: ""
---

<!--
Panduan singkat:
1. Tulis review panjang tempat ini di bawah sini dengan gaya bahasamu sendiri.
2. Taruh foto makanan atau suasana tempatnya di folder \`foto/\` sebelah file ini.
3. Kalau sudah siap tayang di halaman /cerita/, ubah \`status: "draft"\` menjadi \`status: "published"\` lalu salin ke \`src/content/stories/${slug}.md\` (atau kabari asisten untuk sinkronkan).
Kategori: ${category}
-->

## Suasana & Lokasi

(Tulis kesan tempat, parkir, atau patokan di sini...)

## Menu yang Dicoba

(Tulis rasa, porsi, dan menu favoritmu di sini...)

## Catatan Harga & Penilaian Pribadi

(Kisaran harga, rating pribadi 1-5, dan apakah layak didatangi lagi...)
`;
}

function writeGuideReadme() {
  const readmePath = path.join(DOCS_MEDIA_DIR, 'README.md');
  const content = `# Folder Dokumentasi Foto & Review Panjang (Jajanin Bandung)

Setiap tempat makan di \`src/content/places/\` otomatis punya satu folder khusus di sini dengan nama sesuai slug tempatnya (misalnya \`dokumentasi/bakmi-aseu/\`).

## Struktur per Tempat
- \`foto/\` — taruh foto makanan atau foto tempat (\`.webp\`, \`.jpg\`, \`.png\`, disarankan < 300 KB). Saat skrip sinkronisasi berjalan, foto otomatis ikut disalin ke \`public/images/places/<slug>/\`.
- \`review.md\` — tempat menulis atau mengedit review panjang khusus tempat tersebut.

## Pembuatan Folder Otomatis (Responsif)
Folder baru otomatis dibuat segera setelah kamu menambahkan tempat baru lewat salah satu cara berikut:
1. Menjalankan watcher otomatis: \`npm run watch:folders\` (tetap menyala di terminal sambil kamu mengedit Excel atau menambah file di \`src/content/places/\`).
2. Menjalankan sinkronisasi Excel: \`npm run sync:excel\`.
3. Menjalankan \`npm run sync:folders\`, \`npm run dev\`, atau \`npm run build\`.
`;
  fs.writeFileSync(readmePath, content, 'utf-8');
}

export function syncAllPlaceFolders() {
  fs.mkdirSync(DOCS_MEDIA_DIR, { recursive: true });
  writeGuideReadme();

  let totalPlaces = 0;
  let createdFolders = 0;
  let createdReviews = 0;
  let syncedPhotos = 0;

  const files = fs
    .readdirSync(PLACES_DIR)
    .filter((f) => f.endsWith('.md'))
    .sort();

  for (const file of files) {
    totalPlaces += 1;
    const slug = file.replace(/\.md$/, '');
    const txt = fs.readFileSync(path.join(PLACES_DIR, file), 'utf-8');
    const name = extractField(txt, 'name') || slug;
    const category = extractField(txt, 'category') || '-';

    const placeDocDir = path.join(DOCS_MEDIA_DIR, slug);
    const fotoDir = path.join(placeDocDir, 'foto');
    const reviewFile = path.join(placeDocDir, 'review.md');

    if (!fs.existsSync(placeDocDir)) createdFolders += 1;
    fs.mkdirSync(fotoDir, { recursive: true });

    const fotoEntries = fs.readdirSync(fotoDir, { withFileTypes: true });
    const imageFiles = fotoEntries.filter(
      (ent) => ent.isFile() && IMAGE_EXTS.has(path.extname(ent.name).toLowerCase())
    );

    const gitkeep = path.join(fotoDir, '.gitkeep');
    if (imageFiles.length === 0 && !fs.existsSync(gitkeep)) {
      fs.writeFileSync(gitkeep, '', 'utf-8');
    }

    if (imageFiles.length > 0) {
      const pubTarget = path.join(PUBLIC_PLACES_IMG_DIR, slug);
      fs.mkdirSync(pubTarget, { recursive: true });
      for (const img of imageFiles) {
        const src = path.join(fotoDir, img.name);
        const dest = path.join(pubTarget, img.name);
        const srcStat = fs.statSync(src);
        const needCopy = !fs.existsSync(dest) || srcStat.mtimeMs > fs.statSync(dest).mtimeMs;
        if (needCopy) {
          fs.copyFileSync(src, dest);
          syncedPhotos += 1;
        }
      }
    }

    // Buat review.md hanya jika belum ada (tidak pernah menimpa tulisan pemilik)
    if (!fs.existsSync(reviewFile)) {
      const existingStory = path.join(STORIES_DIR, `${slug}.md`);
      if (fs.existsSync(existingStory)) {
        fs.copyFileSync(existingStory, reviewFile);
      } else {
        fs.writeFileSync(reviewFile, buildReviewTemplate(slug, name, category), 'utf-8');
      }
      createdReviews += 1;
    }
  }

  return { totalPlaces, createdFolders, createdReviews, syncedPhotos };
}

const isDirectRun =
  process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url);

if (isDirectRun) {
  const stats = syncAllPlaceFolders();
  console.log(
    `Sinkronisasi folder dokumentasi OK: ${stats.totalPlaces} tempat dicek (${stats.createdFolders} folder baru, ${stats.createdReviews} file review baru, ${stats.syncedPhotos} foto disalin).`
  );
}
