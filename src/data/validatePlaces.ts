import type { CollectionEntry } from 'astro:content';

export function assertValidPlacesCollection(entries: CollectionEntry<'places'>[]): void {
  if (entries.length === 0) {
    throw new Error('Koleksi places kosong. Pastikan data migrasi Sprint 2 tersedia di src/content/places/.');
  }

  const seenIds = new Set<string>();

  for (const entry of entries) {
    if (entry.id !== entry.data.id) {
      throw new Error(
        `Slug file "${entry.id}" tidak cocok dengan field frontmatter id "${entry.data.id}".`
      );
    }
    if (seenIds.has(entry.data.id)) {
      throw new Error(`Ditemukan duplikasi slug id "${entry.data.id}" pada koleksi places.`);
    }
    seenIds.add(entry.data.id);
  }

  // Jaga aturan D-017: Bolen Lilit Yogya dan Bolen Kartika Sari tidak boleh digabung.
  if (!seenIds.has('bolen-lilit-yogya') || !seenIds.has('bolen-kartika-sari')) {
    throw new Error(
      'Integritas D-017 gagal: bolen-lilit-yogya dan bolen-kartika-sari wajib tetap menjadi dua entitas listing terpisah.'
    );
  }
}

export function getPublishedPlaces(entries: CollectionEntry<'places'>[]): CollectionEntry<'places'>[] {
  return entries.filter(
    (entry) => entry.data.contentStatus === 'published' && entry.data.visited === true
  );
}
