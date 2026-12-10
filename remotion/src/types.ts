import {z} from 'zod';

// One slice of the signature $100 bar. value is dollars out of 100 (computed by pipeline/split.py).
export const slice = z.object({
  label: z.string(),
  value: z.number(),
  profit: z.boolean().optional(),
});

// Small lower-corner note: the exact figure + where it comes from. Never read aloud.
export const source = z.object({
  figure: z.string(),
  ref: z.string(),
});

export const sceneTypes = [
  'hero', // Blender intro (assets/hero/intro.mp4) with the title on top; falls back to 3D bill
  'sting', // Blender logo sting (assets/hero/sting.mp4)
  'title', // big text on cream, optional kicker
  'chapter', // chapter card with number
  'bar', // the $100 bar, slices revealed up to `upTo`
  'number', // one big number landing, with a human comparison line
  'bars', // simple horizontal bar chart
  'line', // line chart over years
  'waffle', // 100 squares = $100, coloured by category (data values sum to ~100)
  'photo', // real photo (Wikimedia Commons) with slow zoom, labels, credit
  'three-bill', // 3D $100 bill, optionally slicing
  'three-store', // 3D low-poly warehouse store
  'three-hotdog', // 3D hot dog + soda combo on a price tag
  'summary', // "Where your $100 went"
  'teaser', // next-episode line
] as const;

export const scene = z.object({
  id: z.string(),
  type: z.enum(sceneTypes),
  seconds: z.number().positive(),
  narration: z.string().default(''), // spoken text; pipeline/tts.py reads it
  title: z.string().optional(),
  kicker: z.string().optional(),
  value: z.string().optional(), // for 'number'
  comparison: z.string().optional(),
  instant: z.boolean().optional(), // start with entry animations already finished (Short frame 0 = thumbnail)
  upTo: z.number().optional(), // for 'bar': how many slices are visible
  highlight: z.number().optional(), // index of slice to highlight
  data: z.array(z.object({label: z.string(), value: z.number()})).optional(),
  unit: z.string().optional(),
  photo: z.object({file: z.string(), credit: z.string()}).optional(),
  labels: z.array(z.object({text: z.string(), x: z.number(), y: z.number()})).optional(),
  source: source.optional(),
  transition: z.enum(['fade', 'slide', 'wipe', 'flip', 'push', 'none']).optional(), // into this scene; default picked by type
});

export const episode = z.object({
  slug: z.string(),
  title: z.string(),
  placeholder: z.boolean().default(false), // true => numbers are fake, a red banner is drawn
  audio: z.string().optional(), // file under remotion/public, e.g. episodes/costco/narration.mp3
  captions: z.array(z.object({start: z.number(), end: z.number(), text: z.string()})).optional(),
  split: z.object({slices: z.array(slice)}),
  scenes: z.array(scene),
  thumbnail: z.object({object: z.enum(['hotdog', 'bill', 'store']), number: z.string(), words: z.string()}).optional(),
});

export type Episode = z.infer<typeof episode>;
export type Scene = z.infer<typeof scene>;
export type Slice = z.infer<typeof slice>;
