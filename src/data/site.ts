export const siteConfig = {
  // Nama sementara sesuai keputusan D-001; ganti di satu tempat ini saat nama publik ditetapkan.
  siteTitle: 'Bandung Food Guide',
  isTemporaryTitle: true,
  tagline: 'Daftar tempat makan dan ngopi di Bandung Raya yang udah beneran gue cobain sendiri.',
  description:
    'Catatan pribadi tempat makan, jajanan, dan kopi di Bandung Raya yang udah pernah gue datengin atau pesen sendiri, lengkap dengan patokan jalan apa adanya.',
  language: 'id',
  regions: [
    'Kota Bandung',
    'Kabupaten Bandung',
    'Kabupaten Bandung Barat',
    'Kota Cimahi',
  ],
  pendingRegionNote: 'Buat daerah Sumedang sementara ini belum gue masukin dulu.',
} as const;

export function withBase(path = ''): string {
  const base = import.meta.env.BASE_URL.replace(/\/$/, '');
  const clean = path.replace(/^\//, '');
  return clean ? `${base}/${clean}` : `${base}/`;
}
