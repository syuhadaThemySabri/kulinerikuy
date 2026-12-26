import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { placeSchema } from '../src/data/schemas.ts';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, '..');
const PLACES_DIR = path.join(ROOT, 'src', 'content', 'places');

function parseScalar(raw) {
  const s = raw.trim();
  if (s === 'true') return true;
  if (s === 'false') return false;
  if (s === 'null') return null;
  if (s === '[]') return [];
  return JSON.parse(s);
}

function parseFrontmatter(markdown) {
  const match = markdown.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  assert(match, 'Frontmatter YAML tidak ditemukan');
  const lines = match[1].split(/\r?\n/);
  const data = {};

  let i = 0;
  while (i < lines.length) {
    const line = lines[i];
    if (!line.trim()) {
      i += 1;
      continue;
    }
    const colon = line.indexOf(':');
    const key = line.slice(0, colon).trim();
    const rest = line.slice(colon + 1).trim();

    if (rest !== '') {
      data[key] = parseScalar(rest);
      i += 1;
      continue;
    }

    i += 1;
    const list = [];
    const obj = {};
    let isList = false;

    while (i < lines.length && (lines[i].startsWith('  ') || !lines[i].trim())) {
      const sub = lines[i];
      if (!sub.trim()) {
        i += 1;
        continue;
      }
      if (sub.startsWith('  - ')) {
        isList = true;
        const valPart = sub.slice(4).trim();
        const subColon = valPart.indexOf(':');
        if (subColon > 0 && !valPart.startsWith('"')) {
          const itemObj = {
            [valPart.slice(0, subColon).trim()]: parseScalar(valPart.slice(subColon + 1)),
          };
          i += 1;
          while (i < lines.length && lines[i].startsWith('    ')) {
            const inner = lines[i].trim();
            const ic = inner.indexOf(':');
            itemObj[inner.slice(0, ic).trim()] = parseScalar(inner.slice(ic + 1));
            i += 1;
          }
          list.push(itemObj);
        } else {
          list.push(parseScalar(valPart));
          i += 1;
        }
      } else {
        const inner = sub.trim();
        const ic = inner.indexOf(':');
        obj[inner.slice(0, ic).trim()] = parseScalar(inner.slice(ic + 1));
        i += 1;
      }
    }

    data[key] = isList ? list : obj;
  }

  return data;
}

const files = fs.readdirSync(PLACES_DIR).filter((f) => f.endsWith('.md')).sort();
assert(files.length >= 71, `Minimal 71 file places aktif, ditemukan ${files.length}`);

const seenIds = new Set();
const seenUrls = new Set();
let publishedCount = 0;
let reviewCount = 0;

for (const file of files) {
  const slug = file.replace(/\.md$/, '');
  const raw = fs.readFileSync(path.join(PLACES_DIR, file), 'utf-8');
  const parsed = placeSchema.parse(parseFrontmatter(raw));

  assert.equal(parsed.id, slug, `Slug file ${slug} != id ${parsed.id}`);
  assert(!seenIds.has(parsed.id), `Duplikasi slug: ${parsed.id}`);
  seenIds.add(parsed.id);

  for (const link of parsed.mapsLinks) {
    assert(!seenUrls.has(link.url), `Duplikasi URL Maps ${link.url} di ${parsed.id}`);
    seenUrls.add(link.url);
  }

  if (parsed.contentStatus === 'published') publishedCount += 1;
  else reviewCount += 1;
}

assert(seenIds.has('bolen-lilit-yogya') && seenIds.has('bolen-kartika-sari'), 'D-017 gagal');

console.log(
  `Verifikasi places OK: ${files.length} file valid (${publishedCount} published, ${reviewCount} needs_review, ${seenUrls.size} tautan Google Maps unik).`
);
