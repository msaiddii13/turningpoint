import { NextResponse } from 'next/server';
export async function POST(request:Request){
 try{const body=await request.json();if(!body||typeof body!=='object'||typeof body.name!=='string'||!body.name.trim()||typeof body.message!=='string'||!body.message.trim()||typeof body.email!=='string'||!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(body.email)||!['0','1','2','3','4','5','6'].includes(String(body.service)))return NextResponse.json({success:false},{status:400});
 // Production integration hook: add approved email provider and consent/retention policy here. Demo deliberately does not store or send data.
 return NextResponse.json({success:true,demo:true});}catch{return NextResponse.json({success:false},{status:400});}
}
