import {inviteCode,renderInvitation} from '../lib/invite-page.js';
export default async function handler(req,res) {
  res.setHeader('Cache-Control','no-store');
  res.setHeader('X-Content-Type-Options','nosniff');
  res.setHeader('Referrer-Policy','no-referrer');
  res.setHeader('Content-Security-Policy',"default-src 'none'; script-src 'self'; connect-src 'self'; img-src 'self'; style-src 'unsafe-inline'; base-uri 'none'; frame-ancestors 'none'");
  if (!['GET','HEAD'].includes(req.method)) {res.setHeader('Allow','GET, HEAD');return res.status(405).end();}
  const code=inviteCode(req.query.code);
  if (!code) return res.status(404).send('Invitation not found.');
  const key=process.env.HOOPCUT_INVITE_PUBLIC_KEY;
  if (!key) return res.status(503).send('Invitations are temporarily unavailable. Please try again.');
  try {
    const reply=await fetch('https://cfskhucnihvnhcxoleaq.supabase.co/rest/v1/rpc/hc_pro_test_invite_public',{
      method:'POST',headers:{apikey:key,'Content-Type':'application/json'},body:JSON.stringify({p_code:code}),signal:AbortSignal.timeout(5000)});
    if (!reply.ok) throw new Error('lookup_unavailable');
    const invite=await reply.json();
    if (!invite || invite.code!==code) return res.status(404).send('This invitation could not be found. Ask your friend for a new link.');
    res.setHeader('Content-Type','text/html; charset=utf-8');
    return res.status(200).send(req.method==='HEAD'?'':renderInvitation(invite));
  }catch {return res.status(503).send('Invitations are temporarily unavailable. Please try again.');}
}
