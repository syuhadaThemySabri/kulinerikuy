export const CATEGORY_IDS = [
  'mie-miean',
  'bakso-baso-tahu',
  'sate-satean',
  'soto-sop',
  'nasi-teman',
  'jajanan-cemilan',
  'western-mancanegara',
  'roti-kue-pastry',
  'kopi-teh',
] as const;

export type CategoryId = (typeof CATEGORY_IDS)[number];

export interface CategoryItem {
  id: CategoryId;
  indexLabel: string;
  name: string;
  scopeDescription: string;
}

export const categories: readonly CategoryItem[] = [
  {
    id: 'mie-miean',
    indexLabel: '01',
    name: 'Mie-Miean',
    scopeDescription: 'Mie ayam, bakmi, yamin, mie baso, lomie, ramen, sampe cuanki. Kategori paling rame di daftar gue.',
  },
  {
    id: 'bakso-baso-tahu',
    indexLabel: '02',
    name: 'Bakso, Baso Tahu & Kawan-Kawan',
    scopeDescription: 'Baso tahu sama batagor langganan, dari yang di pinggir jalan sampe yang cabangnya udah banyak.',
  },
  {
    id: 'sate-satean',
    indexLabel: '03',
    name: 'Sate-Satean',
    scopeDescription: 'Segala macem per-sate-an yang udah sempet gue jajal di Bandung, termasuk sate Padang.',
  },
  {
    id: 'soto-sop',
    indexLabel: '04',
    name: 'Soto, Sop, dan Kolega',
    scopeDescription: 'Soto Bandung, soto tendaan, sop konro, dan makanan berkuah anget sejenisnya.',
  },
  {
    id: 'nasi-teman',
    indexLabel: '05',
    name: 'Nasi dan Temen-temennya',
    scopeDescription: 'Nasi goreng bistik, ayam, bebek, pecel ayam sambal mangga, perkedel, sampe seafood buat temen makan nasi.',
  },
  {
    id: 'jajanan-cemilan',
    indexLabel: '06',
    name: 'Jajanan & Camilan',
    scopeDescription: 'Pempek, taiyaki pinggir jalan, cokelat lokal, sampe sekoteng buat nyemil santai.',
  },
  {
    id: 'western-mancanegara',
    indexLabel: '07',
    name: 'Western & Mancanegara',
    scopeDescription: 'Burger, pizza, dan makanan luar lainnya yang belum punya kategori sendiri.',
  },
  {
    id: 'roti-kue-pastry',
    indexLabel: '08',
    name: 'Roti, Kue, dan Pastry',
    scopeDescription: 'Roti jadul, bakery, cheesecake, pastry, sampe bolen buat dibawa pulang.',
  },
  {
    id: 'kopi-teh',
    indexLabel: '09',
    name: 'Kopi dan Teh',
    scopeDescription: 'Dari kedai kopi sarapan pagi, pabrik kopi lawas, coffee shop, roastery, sampe tempat ngeteh.',
  },
];
