import type { APIRoute } from 'astro';
import { getCollection } from 'astro:content';
import { categories } from '../data/categories';
import { getPublishedPlaces } from '../data/validatePlaces';

export const GET: APIRoute = async ({ site }) => {
  const baseOrigin = site ? site.toString().replace(/\/$/, '') : 'https://syuhadaThemySabri.github.io';
  const basePath = import.meta.env.BASE_URL.replace(/\/$/, '');
  const fullUrl = (path = '') => {
    const clean = path.replace(/^\//, '');
    return clean ? `${baseOrigin}${basePath}/${clean}` : `${baseOrigin}${basePath}/`;
  };

  const allPlaces = await getCollection('places');
  const publishedPlaces = getPublishedPlaces(allPlaces);
  const publishedStories = (await getCollection('stories')).filter(
    (story) => story.data.contentStatus === 'published'
  );

  const urls: string[] = [
    fullUrl(''),
    fullUrl('direktori/'),
    fullUrl('cerita/'),
    fullUrl('tentang/'),
    ...categories.map((cat) => fullUrl(`kategori/${cat.id}/`)),
    ...publishedStories.map((story) => fullUrl(`cerita/${story.id}/`)),
    ...publishedPlaces.map((place) => fullUrl(`tempat/${place.data.id}/`)),
  ];

  const body = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${urls.map((loc) => `  <url><loc>${loc}</loc></url>`).join('\n')}
</urlset>
`;

  return new Response(body, {
    headers: {
      'Content-Type': 'application/xml; charset=utf-8',
    },
  });
};
