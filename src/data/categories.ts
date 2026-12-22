export interface CategoryItem {
  id:
    | 'mie-miean'
    | 'bakso-baso-tahu'
    | 'sate-satean'
    | 'soto-sop'
    | 'nasi-teman'
    | 'jajanan-cemilan'
    | 'western-mancanegara'
    | 'roti-kue-pastry'
    | 'kopi-teh';
  indexLabel: string;
  name: string;
  scopeDescription: string;
}

export const categories: readonly CategoryItem[] = [
  {
    id: 'mie-miean',
    indexLabel: '01',
    name: 'Mie-Miean',
    scopeDescription: 'Mie ayam, bakmi, mie baso, lomie, ramen, cuanki, dan hidangan berbasis mie.',
  },
  {
    id: 'bakso-baso-tahu',
    indexLabel: '02',
    name: 'Bakso, Baso Tahu & Kawan-Kawan',
    scopeDescription: 'Bakso, baso tahu, batagor, dan hidangan sejenis yang sekeluarga secara kuliner.',
  },
  {
    id: 'sate-satean',
    indexLabel: '03',
    name: 'Sate-Satean',
    scopeDescription: 'Berbagai jenis sate, mulai dari sate ayam, kambing, sapi, hingga sate Padang.',
  },
  {
    id: 'soto-sop',
    indexLabel: '04',
    name: 'Soto, Sop, dan Kolega',
    scopeDescription: 'Soto Bandung, soto santan maupun bening, sop konro, dan hidangan berkuah hangat lainnya.',
  },
  {
    id: 'nasi-teman',
    indexLabel: '05',
    name: 'Nasi dan Temen-temennya',
    scopeDescription: 'Nasi goreng, olahan ayam, bebek, pecel, perkedel, boga bahari, dan makan utama pendamping nasi.',
  },
  {
    id: 'jajanan-cemilan',
    indexLabel: '06',
    name: 'Jajanan & Camilan',
    scopeDescription: 'Pempek, sekoteng, cokelat lokal, kudapan sore, dan jajanan kaki lima.',
  },
  {
    id: 'western-mancanegara',
    indexLabel: '07',
    name: 'Western & Mancanegara',
    scopeDescription: 'Burger, pizza, dan sajian internasional lain di luar kategori khusus.',
  },
  {
    id: 'roti-kue-pastry',
    indexLabel: '08',
    name: 'Roti, Kue, dan Pastry',
    scopeDescription: 'Roti klasik, bakery, pastry, bolen oleh-oleh, cheesecake, dan hidangan manis panggang.',
  },
  {
    id: 'kopi-teh',
    indexLabel: '09',
    name: 'Kopi dan Teh',
    scopeDescription: 'Kedai kopi pagi, kopitiam, roastery, hingga rumah teh untuk duduk santai.',
  },
];
