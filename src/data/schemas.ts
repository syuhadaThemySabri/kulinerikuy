import { z } from 'astro/zod';
import { CATEGORY_IDS } from './categories.ts';
import { TAG_IDS } from './tags.ts';

export const SLUG_REGEX = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;

export const ALLOWED_REGIONS = [
  'Kota Bandung',
  'Kabupaten Bandung',
  'Kabupaten Bandung Barat',
  'Kota Cimahi',
  'Kabupaten Sumedang',
] as const;

export const mapsLinkSchema = z.object({
  label: z.string().trim().min(1, 'Label cabang tidak boleh string kosong.').optional(),
  url: z
    .string()
    .url('Tautan peta harus berupa URL yang valid.')
    .refine((val) => val.startsWith('https://'), {
      message: 'Tautan Google Maps wajib memakai protokol https://.',
    }),
  verified: z.boolean().default(false),
});

export const photoSchema = z.object({
  src: z.string().trim().min(1, 'Path foto tidak boleh kosong.'),
  alt: z.string().trim().min(1, 'Alt text foto wajib diisi secara jujur.'),
  attribution: z.string().trim().min(1).optional(),
});

export const sourceTraceSchema = z.object({
  sourceFile: z.enum(['KULINERIKUY.txt', 'OWNER_ADDITION']),
  sourceSection: z.string().trim().min(1),
  sourceIndex: z.number().int().positive(),
  sourceLine: z.number().int().positive().nullable(),
  rawLine: z.string(),
});

export const placeSchema = z
  .object({
    id: z
      .string()
      .regex(SLUG_REGEX, 'Slug id wajib huruf kecil, angka, dan tanda hubung tunggal.'),
    name: z.string().trim().min(1, 'Nama tempat wajib diisi.'),
    category: z.enum(CATEGORY_IDS),
    classificationStatus: z.enum(['owner_confirmed', 'proposed', 'needs_decision']),
    foodTypes: z.array(z.string().trim().min(1)).default([]),
    tags: z.array(z.enum(TAG_IDS)).default([]),
    area: z.array(z.string().trim().min(1)).default([]),
    proposedArea: z.array(z.string().trim().min(1)).default([]),
    district: z.string().trim().min(1).optional(),
    cityOrRegency: z.enum(ALLOWED_REGIONS).optional(),
    locationNoteRaw: z.string(),
    addressText: z.string().trim().min(1).optional(),
    hasMultipleBranches: z.boolean().default(false),
    mapsLinks: z.array(mapsLinkSchema).default([]),
    allowPublishWithoutMaps: z.boolean().default(false),
    locationStatus: z.enum(['unverified', 'partially_verified', 'verified']),
    visited: z.boolean(),
    personalNote: z.string().trim().min(1).optional(),
    personalRating: z.number().min(1).max(5).optional(),
    wouldRevisit: z.boolean().optional(),
    longReviewStatus: z
      .enum(['none', 'available_unformatted', 'published'])
      .default('none'),
    storySlug: z.string().regex(SLUG_REGEX).optional(),
    photos: z.array(photoSchema).default([]),
    featured: z.boolean().default(false),
    contentStatus: z.enum(['draft', 'needs_review', 'published']),
    sourceTrace: sourceTraceSchema,
    sourceNotes: z.array(z.string().trim().min(1)).default([]),
  })
  .superRefine((data, ctx) => {
    if (data.contentStatus === 'published') {
      if (!data.visited) {
        ctx.addIssue({
          code: z.ZodIssueCode.custom,
          path: ['visited'],
          message: 'Listing berstatus published wajib sudah pernah dicoba (visited: true).',
        });
      }
      const hasVerifiedMap = data.mapsLinks.some((item) => item.verified);
      const hasApprovedFallback =
        data.allowPublishWithoutMaps && Boolean(data.locationNoteRaw.trim());
      if (!hasVerifiedMap && !hasApprovedFallback) {
        ctx.addIssue({
          code: z.ZodIssueCode.custom,
          path: ['mapsLinks'],
          message:
            'Listing berstatus published wajib memiliki minimal satu tautan Google Maps terverifikasi di mapsLinks (D-009), kecuali diberi pengecualian allowPublishWithoutMaps (D-024).',
        });
      }
      if (data.classificationStatus === 'needs_decision') {
        ctx.addIssue({
          code: z.ZodIssueCode.custom,
          path: ['classificationStatus'],
          message: 'Listing berstatus published tidak boleh masih berstatus needs_decision.',
        });
      }
      if (data.cityOrRegency === 'Kabupaten Sumedang') {
        ctx.addIssue({
          code: z.ZodIssueCode.custom,
          path: ['cityOrRegency'],
          message: 'Cakupan Kabupaten Sumedang masih ditunda dan belum dapat dipublikasikan.',
        });
      }
    }

    if (data.locationStatus === 'verified' && !data.mapsLinks.some((item) => item.verified)) {
      ctx.addIssue({
        code: z.ZodIssueCode.custom,
        path: ['locationStatus'],
        message: 'Status lokasi verified membutuhkan minimal satu tautan peta terverifikasi.',
      });
    }
  });

export const storyBaseFields = {
  title: z.string().trim().min(1, 'Judul cerita wajib diisi.'),
  summary: z.string().trim().min(1, 'Ringkasan cerita wajib diisi.'),
  personalRating: z.number().min(1).max(5).optional(),
  wouldRevisit: z.boolean().optional(),
  priceRangeNote: z.string().trim().min(1).optional(),
  visitDate: z.string().trim().min(1).optional(),
  photos: z.array(photoSchema).default([]),
  contentStatus: z.enum(['draft', 'needs_review', 'published']),
  sourceFile: z.string().trim().min(1).optional(),
};

export type PlaceData = z.infer<typeof placeSchema>;
