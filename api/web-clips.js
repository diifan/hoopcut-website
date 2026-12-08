import commerceVerifier from '../lib/commerce-verifier.js';
import {createHmac} from 'node:crypto';
export default async function handler(req,res){
 if(req.query?.hcCommerceVerifier==='1')return commerceVerifier(req,res);
 res.setHeader('Content-Type','application/json');res.setHeader('Cache-Control','no-store');
 const fail=(status,error)=>{res.statusCode=status;res.end(JSON.stringify({error}));};
 if(req.method!=='POST')return fail(405,'method_not_allowed');
 if(Number(req.headers['content-length'])>16384)return fail(413,'body_too_large');
 const host=req.headers.host;
 if(!host||req.headers.origin!==`https://${host}`)return fail(403,'origin_not_allowed');
 const secret=process.env.HC_CLIPS_WEB_SECRET;if(!secret)return fail(503,'not_configured');
 let b=req.body;try{if(typeof b==='string')b=JSON.parse(b);if(!b||typeof b!=='object'||Array.isArray(b)||Buffer.byteLength(JSON.stringify(b))>16384)throw Error();}catch{return fail(400,'invalid_request');}
 if(!['create','complete','status','download','cancel'].includes(b.action))return fail(400,'invalid_action');
 if(b.action==='create'){
  const ip=process.env.VERCEL==='1'?req.headers['x-vercel-forwarded-for']:req.socket?.remoteAddress;
  if(typeof ip!=='string'||ip.includes(','))return fail(503,'trusted_ingress_required');
  b.data={...(b.data||{}),rate_key:createHmac('sha256',secret).update(ip).digest('hex')};
 }
 try{
  const response=await fetch('https://cfskhucnihvnhcxoleaq.supabase.co/functions/v1/web-clips-bridge',{method:'POST',headers:{'Content-Type':'application/json','x-hc-web':secret},body:JSON.stringify({environment:process.env.VERCEL_ENV==='production'?'production':'staging',action:b.action,id:b.id,data:b.data||{}}),signal:AbortSignal.timeout(20000),redirect:'error'});
  const data=await response.json();res.statusCode=response.status;res.end(JSON.stringify(data));
 }catch{return fail(503,'service_unavailable');}
}
