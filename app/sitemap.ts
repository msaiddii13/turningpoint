import type { MetadataRoute } from 'next';
import data from '../content/data.json';
export default function sitemap():MetadataRoute.Sitemap{const host=process.env.VERCEL_PROJECT_PRODUCTION_URL||process.env.VERCEL_URL;const base=host?`https://${host}`:'http://localhost:3000';return ['ar','en'].flatMap(locale=>data.slugs.map(slug=>({url:`${base}/${locale}${slug?'/'+slug:''}`,alternates:{languages:{ar:`${base}/ar${slug?'/'+slug:''}`,en:`${base}/en${slug?'/'+slug:''}`}}})));}
