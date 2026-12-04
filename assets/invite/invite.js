// Best-effort diagnostics only; never delays navigation or awards referral credit.
const code=location.pathname.split('/').filter(Boolean)[1];
function record(event){
 if(!/^[a-f0-9]{12}$/i.test(code)||!crypto.randomUUID)return;
 const data=JSON.stringify({code,event,id:crypto.randomUUID()});
 fetch('/api/invite-event',{method:'POST',headers:{'Content-Type':'application/json'},body:data,keepalive:true}).catch(()=>{});
}
record('page_view');
document.querySelector('.download')?.addEventListener('click',()=>record('download_clicked'));
document.querySelector('.open')?.addEventListener('click',()=>record('open_app_clicked'));
