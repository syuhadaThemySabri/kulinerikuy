export const TAG_IDS = [
  'multi-cabang',
  'tendaan',
  'masuk-gang',
  'pujasera',
  'sarapan-pagi',
  'oleh-oleh',
  'ada-cerita',
] as const;

export type TagId = (typeof TAG_IDS)[number];

export interface TagDefinition {
  id: TagId;
  label: string;
  description: string;
}

export const tags: readonly TagDefinition[] = [
  {
    id: 'multi-cabang',
    label: 'Banyak cabang',
    description: 'Usaha yang punya lebih dari satu cabang di Bandung Raya.',
  },
  {
    id: 'tendaan',
    label: 'Tendaan / kaki lima',
    description: 'Jualan model tenda atau gerobak pinggir jalan.',
  },
  {
    id: 'masuk-gang',
    label: 'Masuk gang',
    description: 'Posisi tempatnya agak nyempil atau masuk ke dalam gang.',
  },
  {
    id: 'pujasera',
    label: 'Pujasera',
    description: 'Berada di dalam area food court atau pujasera.',
  },
  {
    id: 'sarapan-pagi',
    label: 'Buka pagi',
    description: 'Cocok disamperin pagi buat sarapan atau ngopi pagi.',
  },
  {
    id: 'oleh-oleh',
    label: 'Oleh-oleh',
    description: 'Cocok dibungkus buat dibawa pulang ke luar kota.',
  },
  {
    id: 'ada-cerita',
    label: 'Ada review panjang',
    description: 'Punya catatan cerita makan yang ditulis lebih lengkap.',
  },
];
