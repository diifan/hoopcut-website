import {inviteCode} from '../lib/invite-page.js';
export default async function handler(req,res) {
 res.setHeader('Cache-Control','no-store');
 if(req.method!=='POST')return res.status(405).end();
 if(req.headers.origin && !['https://hoopcut.ai','https://www.hoopcut.ai'].includes(req.headers.origin))return res.status(403).end();
 if(Number(req.headers['content-length']||0)>1024)return res.status(413).end();
 let body=req.body;try{if(typeof body==='string')body=JSON.parse(body)}catch{return res.status(400).end()}
 const code=inviteCode(body?.code),event=body?.event,id=body?.id;
 if(!code || !['page_view','download_clicked','open_app_clicked'].includes(event)||typeof id!=='string'||!/^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i.test(id))return res.status(400).end();
 const key=process.env.HOOPCUT_INVITE_PUBLIC_KEY;if(!key)return res.status(503).end();
 try{
 const r=await fetch('https://cfskhucnihvnhcxoleaq.supabase.co/rest/v1/rpc/hc_pro_test_invite_event',{method:'POST',headers:{apikey:key,'Content-Type':'application/json'},body:JSON.stringify({p_code:code,p_event_id:id,p_event_name:event}),signal:AbortSignal.timeout(3000)});
 return res.status(r.ok?204:503).end();
 }catch{return res.status(503).end()}
}
