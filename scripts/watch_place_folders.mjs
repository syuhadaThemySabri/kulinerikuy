/**
 * Watcher responsif tanpa dependensi eksternal:
 * Memantau `src/content/places/` dan `data/kuliner_bandung_maps_crosscheck.xlsx`.
 * Begitu ada tempat baru masuk ke daftar, folder `dokumentasi/<slug>/foto/` dan
 * `dokumentasi/<slug>/review.md` langsung dibuat otomatis.
 *
 * Jalankan: npm run watch:folders
 */
import { spawnSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { syncAllPlaceFolders } from './sync_place_folders.mjs';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, '..');
const PLACES_DIR = path.join(ROOT, 'src', 'content', 'places');
const DATA_DIR = path.join(ROOT, 'data');

let timer = null;

function runExcelSync() {
  const res = spawnSync('python', [path.join(ROOT, 'scripts/sync_from_excel.py')], {
    cwd: ROOT,
    stdio: 'inherit',
  });
  if (res.status !== 0) {
    console.error(`[watch:folders] Gagal menjalankan sync_from_excel.py (exit ${res.status})`);
  }
}

function runFolderSync() {
  const stats = syncAllPlaceFolders();
  console.log(
    `[watch:folders] OK: ${stats.totalPlaces} tempat dicek (${stats.createdFolders} folder baru, ${stats.createdReviews} review baru, ${stats.syncedPhotos} foto disalin).`
  );
}

function scheduleSync(reason, runExcelFirst = false) {
  if (timer) clearTimeout(timer);
  timer = setTimeout(() => {
    const now = new Date().toLocaleTimeString('id-ID');
    console.log(`\n[${now}] Perubahan terdeteksi (${reason}) -> menyinkronkan folder dokumentasi...`);
    if (runExcelFirst) {
      runExcelSync();
    } else {
      runFolderSync();
    }
  }, 450);
}

console.log('[watch:folders] Sinkronisasi awal...');
runFolderSync();

console.log('[watch:folders] Aktif memantau:');
console.log(`  - ${PLACES_DIR}`);
console.log(`  - ${path.join(DATA_DIR, 'kuliner_bandung_maps_crosscheck.xlsx')}`);
console.log('Tekan Ctrl+C untuk berhenti.\n');

fs.watch(PLACES_DIR, (_eventType, filename) => {
  if (filename && filename.endsWith('.md')) {
    scheduleSync(`places/${filename}`, false);
  }
});

if (fs.existsSync(DATA_DIR)) {
  fs.watch(DATA_DIR, (_eventType, filename) => {
    if (filename === 'kuliner_bandung_maps_crosscheck.xlsx') {
      scheduleSync('Excel diperbarui', true);
    }
  });
}
