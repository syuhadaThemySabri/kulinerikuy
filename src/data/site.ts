export const siteConfig = {
  // Nama sementara sesuai keputusan D-001; ganti di satu tempat ini saat nama publik ditetapkan.
  siteTitle: 'Bandung Food Guide',
  isTemporaryTitle: true,
  tagline: 'Catatan tempat makan dan minum di Bandung Raya yang benar-benar pernah dicoba langsung.',
  description:
    'Panduan kuliner personal Bandung Raya berisi daftar tempat makan dan minum berdasarkan kunjungan nyata, disajikan ringkas tanpa ulasan atau data lokasi karangan.',
  language: 'id',
  regions: [
    'Kota Bandung',
    'Kabupaten Bandung',
    'Kabupaten Bandung Barat',
    'Kota Cimahi',
  ],
  pendingRegionNote: 'Cakupan wilayah Sumedang masih ditunda menunggu keputusan kurasi berikutnya.',
  // Angka faktual dari data/inventory.json hasil audit Sprint 0.
  inventoryStats: {
    recordedEntries: 74,
    categoryCount: 9,
    publishedEntries: 0,
    pendingLongReviews: 5,
  },
} as const;

export function withBase(path = ''): string {
  const base = import.meta.env.BASE_URL.replace(/\/$/, '');
  const clean = path.replace(/^\//, '');
  return clean ? `${base}/${clean}` : `${base}/`;
}
