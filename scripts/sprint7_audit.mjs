import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, '..');
const DIST = path.join(ROOT, 'dist');
const BASE = '/jajaninbandung';

function walkFiles(dir, acc = []) {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) walkFiles(full, acc);
    else acc.push(full);
  }
  return acc;
}

assert(fs.existsSync(DIST), 'Folder dist/ belum ada. Jalankan npm run build terlebih dahulu.');
assert(fs.existsSync(path.join(DIST, '.nojekyll')), 'dist/.nojekyll hilang');
assert(fs.existsSync(path.join(DIST, 'robots.txt')), 'dist/robots.txt hilang');
assert(fs.existsSync(path.join(DIST, 'sitemap.xml')), 'dist/sitemap.xml hilang');

const allFiles = walkFiles(DIST);
const htmlFiles = allFiles.filter((f) => f.endsWith('.html')).sort();
assert(htmlFiles.length >= 20, `Harusnya minimal 20 halaman HTML, ditemukan ${htmlFiles.length}`);

// Map valid internal routes in dist/
function routeExists(href) {
  const withoutHash = href.split('#')[0];
  const withoutQuery = withoutHash.split('?')[0];
  if (!withoutQuery) return true;
  if (!withoutQuery.startsWith(BASE)) return false;

  const rel = withoutQuery.slice(BASE.length).replace(/^\/+/, '');
  if (!rel) return fs.existsSync(path.join(DIST, 'index.html'));

  const direct = path.join(DIST, rel);
  if (fs.existsSync(direct) && fs.statSync(direct).isFile()) return true;
  const asIndex = path.join(DIST, rel, 'index.html');
  if (fs.existsSync(asIndex)) return true;
  return false;
}

const titles = new Set();
let checkedLinks = 0;

for (const file of htmlFiles) {
  const relPath = path.relative(DIST, file).replace(/\\/g, '/');
  const html = fs.readFileSync(file, 'utf-8');

  // 1. Copywriting & accessibility basics
  assert(!html.includes('\u2014'), `Karakter em dash ditemukan di ${relPath}`);
  assert(html.includes('<html lang="id"'), `Atribut lang="id" hilang di ${relPath}`);
  assert((html.match(/<h1\b/g) || []).length === 1, `Jumlah <h1> bukan 1 di ${relPath}`);
  for (const landmark of ['<header', '<nav', '<main', '<footer']) {
    assert(html.includes(landmark), `Landmark ${landmark} hilang di ${relPath}`);
  }

  // 2. Unique title & required SEO / OG tags
  const titleMatch = html.match(/<title>(.*?)<\/title>/);
  assert(titleMatch && titleMatch[1].trim().length > 0, `Title kosong di ${relPath}`);
  assert(!titles.has(titleMatch[1]), `Title duplikat "${titleMatch[1]}" di ${relPath}`);
  titles.add(titleMatch[1]);

  for (const metaToken of [
    'name="description"',
    'rel="canonical"',
    'property="og:title"',
    'property="og:description"',
    'property="og:url"',
    'property="og:site_name"',
    'name="twitter:card"',
  ]) {
    assert(html.includes(metaToken), `Metadata ${metaToken} hilang di ${relPath}`);
  }

  // 3. Every input/select with id has matching label[for]
  for (const match of html.matchAll(/<(?:input|select)[^>]*\bid="([^"]+)"/g)) {
    const id = match[1];
    assert(html.includes(`for="${id}"`), `Label untuk #${id} hilang di ${relPath}`);
  }

  // 4. Every <img> has alt, width, height
  for (const match of html.matchAll(/<img\b([^>]*)>/g)) {
    const attrs = match[1];
    assert(/\balt=/.test(attrs), `<img> tanpa alt di ${relPath}`);
    assert(/\bwidth=/.test(attrs) && /\bheight=/.test(attrs), `<img> tanpa width/height di ${relPath}`);
  }

  // 5. Internal link & asset check
  for (const match of html.matchAll(/\b(?:href|src)="([^"]+)"/g)) {
    const target = match[1];
    if (
      target.startsWith('http://') ||
      target.startsWith('https://') ||
      target.startsWith('#') ||
      target.startsWith('mailto:')
    ) {
      continue;
    }
    checkedLinks += 1;
    assert(routeExists(target), `Tautan/aset internal rusak "${target}" di ${relPath}`);
  }
}

// 6. Validate sitemap.xml
const sitemap = fs.readFileSync(path.join(DIST, 'sitemap.xml'), 'utf-8');
assert(sitemap.includes('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'), 'Header sitemap tidak valid');
assert(!sitemap.includes('/komponen/'), 'Halaman noindex /komponen/ tidak boleh masuk sitemap.xml');
assert(!sitemap.includes('/404'), 'Halaman 404 tidak boleh masuk sitemap.xml');
const sitemapUrls = [...sitemap.matchAll(/<loc>(.*?)<\/loc>/g)].map((m) => m[1]);
assert(sitemapUrls.length >= 18, `Jumlah URL di sitemap terlalu sedikit: ${sitemapUrls.length}`);

// 7. Validate robots.txt
const robots = fs.readFileSync(path.join(DIST, 'robots.txt'), 'utf-8');
assert(robots.includes('Sitemap: https://syuhadaThemySabri.github.io/jajaninbandung/sitemap.xml'), 'robots.txt belum merujuk sitemap.xml');

console.log(
  `Audit Sprint 7 OK: ${htmlFiles.length} halaman HTML valid, ${checkedLinks} tautan/aset internal utuh, ${sitemapUrls.length} URL di sitemap.xml, robots.txt & .nojekyll tersedia, 0 em dash, 0 broken link.`
);
