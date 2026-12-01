import type { ReactNode } from 'react';
import Script from 'next/script';
import { notFound } from 'next/navigation';
export function generateStaticParams(){return [{locale:'ar'},{locale:'en'}]}
export default async function RootLayout({children,params}:{children:ReactNode;params:Promise<{locale:string}>}){
 const {locale}=await params;if(locale!=='ar'&&locale!=='en')notFound();
 return <html lang={locale} dir={locale==='ar'?'rtl':'ltr'}><head><link rel="stylesheet" href="/site.css"/><link rel="icon" href="/brand/favicon.png" type="image/png"/></head><body>{children}<Script src="/data.js" strategy="beforeInteractive"/><Script src="/render.js" strategy="beforeInteractive"/><Script src="/site.js" strategy="afterInteractive"/></body></html>;
}
