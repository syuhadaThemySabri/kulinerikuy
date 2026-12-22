import { defineCollection, reference, z } from 'astro:content';
import { glob } from 'astro/loaders';
import { placeSchema, storyBaseFields } from './data/schemas';

const places = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/places' }),
  schema: placeSchema,
});

const stories = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/stories' }),
  schema: z.object({
    ...storyBaseFields,
    placeId: reference('places'),
  }),
});

export const collections = { places, stories };
