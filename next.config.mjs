/** @type {import('next').NextConfig} */
const config = { async redirects(){return [{source:'/',destination:'/ar',permanent:false}]},images:{remotePatterns:[{protocol:'https',hostname:'images.unsplash.com'}]}};
export default config;
