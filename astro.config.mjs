import { defineConfig } from 'astro/config';

// Base path mengikuti nama repositori GitHub Pages (/jajaninbandung).
export default defineConfig({
  site: 'https://syuhadaThemySabri.github.io',
  base: '/jajaninbandung',
  output: 'static',
});
