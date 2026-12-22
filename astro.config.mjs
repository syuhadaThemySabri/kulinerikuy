import { defineConfig } from 'astro/config';

// Base path mengikuti nama repositori GitHub Pages saat ini (/kulinerikuy).
// Ubah nilai site dan base di sini bila nama repositori diganti menjelang peluncuran.
export default defineConfig({
  site: 'https://syuhadaThemySabri.github.io',
  base: '/kulinerikuy',
  output: 'static',
});
