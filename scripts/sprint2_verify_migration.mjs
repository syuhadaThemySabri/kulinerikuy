import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { placeSchema } from '../src/data/schemas.ts';
import { CATEGORY_IDS } from '../src/data/categories.ts';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, '..');
const PLACES_DIR = path.join(ROOT, 'src', 'content', 'places');
const INVENTORY_PATH = path.join(ROOT, 'data', 'inventory.json');
const RAW_SOURCE_PATH = path.join(ROOT, 'data', 'source', 'KULINERIKUY.txt');

function parseSimpleYamlFrontmatter(markdown) {
  const match = markdown.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  assert(match, 'Frontmatter YAML tidak ditemukan');
  const lines = match[1].split(/\r?\n/);
  const result = {};
  let currentKey = null;
  let currentObjKey = null;

  for (const line of lines) {
    if (!line.trim()) continue;

    if (line.startsWith('  - ')) {
      assert(currentKey, `Item list tanpa key induk: ${line}`);
      result[currentKey].push(JSON.parse(line.slice(4).trim()));
      continue;
    }

    if (line.startsWith('  ') && currentObjKey) {
      const idx = line.indexOf(':');
      const subKey = line.slice(2, idx).trim();
      const rawVal = line.slice(idx + 1).trim();
      result[currentObjKey][subKey] = rawVal === 'null' ? null : JSON.parse(rawVal);
      continue;
    }

    currentObjKey = null;
    currentKey = null;
    const idx = line.indexOf(':');
    const key = line.slice(0, idx).trim();
    const rawVal = line.slice(idx + 1).trim();

    if (rawVal === '') {
      if (key === 'sourceTrace') {
        result[key] = {};
        currentObjKey = key;
      } else {
        result[key] = [];
        currentKey = key;
      }
    } else if (rawVal === '[]') {
      result[key] = [];
    } else {
      result[key] = JSON.parse(rawVal);
    }
  }

  return result;
}

const inventory = JSON.parse(fs.readFileSync(INVENTORY_PATH, 'utf-8'));
const rawLines = fs
  .readFileSync(RAW_SOURCE_PATH, 'utf-8')
  .split(/\r?\n/)
  .map((l) => l.trim())
  .filter((l) => /^\d+\.\s/.test(l));

const files = fs
  .readdirSync(PLACES_DIR)
  .filter((f) => f.endsWith('.md'))
  .sort();

assert.equal(files.length, 74, `Jumlah file places harus 74, ditemukan ${files.length}`);

const parsedById = new Map();
for (const file of files) {
  const fileSlug = file.replace(/\.md$/, '');
  const content = fs.readFileSync(path.join(PLACES_DIR, file), 'utf-8');
  const rawData = parseSimpleYamlFrontmatter(content);
  const parsed = placeSchema.parse(rawData);

  assert.equal(parsed.id, fileSlug, `Slug file ${fileSlug} tidak cocok dengan id ${parsed.id}`);
  assert(!parsedById.has(parsed.id), `Duplikasi slug: ${parsed.id}`);
  assert(CATEGORY_IDS.includes(parsed.category), `Kategori tidak valid pada ${parsed.id}`);
  assert.equal(parsed.visited, true, `visited harus true pada ${parsed.id}`);
  assert.equal(parsed.locationStatus, 'unverified', `locationStatus awal harus unverified pada ${parsed.id}`);
  assert.equal(parsed.contentStatus, 'needs_review', `contentStatus awal harus needs_review pada ${parsed.id}`);
  assert.equal(parsed.mapsLinks.length, 0, `mapsLinks tidak boleh berisi URL tebakan pada ${parsed.id}`);
  assert.equal(parsed.addressText, undefined, `addressText tidak boleh dikarang pada ${parsed.id}`);
  assert.equal(parsed.district, undefined, `district tidak boleh dikarang pada ${parsed.id}`);
  assert.equal(parsed.cityOrRegency, undefined, `cityOrRegency tidak boleh dikarang pada ${parsed.id}`);

  parsedById.set(parsed.id, parsed);
}

// Pastikan D-017: dua entitas Bolen tetap terpisah.
assert(parsedById.has('bolen-lilit-yogya'), 'bolen-lilit-yogya hilang');
assert(parsedById.has('bolen-kartika-sari'), 'bolen-kartika-sari hilang');
assert.notEqual(
  parsedById.get('bolen-lilit-yogya').name,
  parsedById.get('bolen-kartika-sari').name
);

// Bandingkan 72 baris sumber KULINERIKUY.txt terhadap hasil migrasi.
const migratedSourceLines = [...parsedById.values()]
  .filter((p) => p.sourceTrace.sourceFile === 'KULINERIKUY.txt')
  .sort((a, b) => a.sourceTrace.sourceLine - b.sourceTrace.sourceLine)
  .map((p) => p.sourceTrace.rawLine);

assert.equal(migratedSourceLines.length, 72);
assert.deepEqual(migratedSourceLines, rawLines, 'rawLine hasil migrasi tidak cocok dengan KULINERIKUY.txt');

// Bandingkan seluruh 74 entri terhadap inventory.json.
for (const invEntry of inventory.entries) {
  const migrated = parsedById.get(invEntry.id);
  assert(migrated, `Entri inventaris ${invEntry.id} tidak ditemukan di hasil migrasi`);
  assert.equal(migrated.name, invEntry.nameOriginal);
  assert.equal(migrated.category, invEntry.proposedCategory);
  if (invEntry.locationNoteRaw) {
    assert.equal(migrated.locationNoteRaw, invEntry.locationNoteRaw);
  }
}

// Uji negatif skema: pastikan data tidak valid ditolak dengan pesan yang jelas.
const sampleValid = parsedById.get('mie-baso-akung');

const invalidCases = [
  {
    label: 'kategori tidak terdaftar',
    input: { ...sampleValid, category: 'seafood-bebas' },
  },
  {
    label: 'format slug tidak valid',
    input: { ...sampleValid, id: 'Mie Baso_Akung!' },
  },
  {
    label: 'published tanpa mapsLinks terverifikasi (D-009)',
    input: { ...sampleValid, contentStatus: 'published', mapsLinks: [] },
  },
  {
    label: 'published dengan mapsLinks tetapi belum verified',
    input: {
      ...sampleValid,
      contentStatus: 'published',
      mapsLinks: [{ url: 'https://maps.app.goo.gl/contoh', verified: false }],
    },
  },
  {
    label: 'published tetapi visited false',
    input: {
      ...sampleValid,
      visited: false,
      contentStatus: 'published',
      mapsLinks: [{ url: 'https://maps.app.goo.gl/contoh', verified: true }],
    },
  },
  {
    label: 'published dengan wilayah Kabupaten Sumedang yang masih ditunda',
    input: {
      ...sampleValid,
      cityOrRegency: 'Kabupaten Sumedang',
      contentStatus: 'published',
      mapsLinks: [{ url: 'https://maps.app.goo.gl/contoh', verified: true }],
    },
  },
  {
    label: 'mapsLinks memakai http bukan https',
    input: {
      ...sampleValid,
      mapsLinks: [{ url: 'http://maps.google.com/?q=test', verified: true }],
    },
  },
];

for (const testCase of invalidCases) {
  const res = placeSchema.safeParse(testCase.input);
  assert.equal(res.success, false, `Kasus tidak valid "${testCase.label}" seharusnya ditolak!`);
}

// Uji positif multi-cabang (D-014): beberapa tautan cabang Google Maps diterima ketika valid.
const multiBranchPublished = placeSchema.safeParse({
  ...parsedById.get('bolen-kartika-sari'),
  contentStatus: 'published',
  locationStatus: 'verified',
  mapsLinks: [
    { label: 'Cabang Kebon Kawung', url: 'https://maps.app.goo.gl/cabang1', verified: true },
    { label: 'Cabang Dago', url: 'https://maps.app.goo.gl/cabang2', verified: true },
  ],
});
assert.equal(multiBranchPublished.success, true, 'Dukungan multi-cabang mapsLinks harus valid');

console.log(
  `Verifikasi Sprint 2 OK: 74 file places valid, cocok dengan KULINERIKUY.txt & inventory.json, ${invalidCases.length} uji negatif skema tertolak sesuai aturan, dan multi-cabang siap dipakai.`
);
