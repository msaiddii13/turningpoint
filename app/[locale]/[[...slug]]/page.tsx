import type { Metadata } from 'next';
import { notFound } from 'next/navigation';
import data from '../../../content/data.json';
import pages from '../../../content/pages.json';
type Params={locale:string;slug?:string[]};
export function generateStaticParams(){return data.slugs.map(slug=>({slug:slug?[slug]:[]}))}
function getRoute(p:Params){const slug=p.slug?.join('/')||'';const index=data.slugs.indexOf(slug);if(index<0||!['ar','en'].includes(p.locale))notFound();return {slug,index,lang:p.locale==='en'?1:0};}
export async function generateMetadata({params}:{params:Promise<Params>}):Promise<Metadata>{const p=await params;const {slug,index,lang}=getRoute(p);const suffix=slug?`/${slug}`:'';return {title:`${data.nav[index][lang]} | ${data.brand[lang]}`,description:data.descs[index][lang],alternates:{canonical:`/${p.locale}${suffix}`,languages:{ar:`/ar${suffix}`,en:`/en${suffix}`,'x-default':`/ar${suffix}`}},openGraph:{title:data.headings[index][lang],description:data.descs[index][lang],type:'website',locale:p.locale==='ar'?'ar_QA':'en_US',images:['/brand/og.png']}};}
export default async function Page({params}:{params:Promise<Params>}){const p=await params;const {slug}=getRoute(p);const html=(pages as Record<string,string>)[`${p.locale}/${slug}`];return <div id="site" dangerouslySetInnerHTML={{__html:html}}/>;}
