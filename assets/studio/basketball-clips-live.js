'use strict';
// Public native clips: private signed uploads, durable queue, verified download.
// Only verified rendered output is attached to the preview and download action.
const $=id=>document.getElementById(id),video=$('video');
let objectURL=null,selectedFile=null,run=0,timers=[];
function schedule(callback,ms){const token=run;timers.push(setTimeout(()=>{if(token===run)callback()},ms))}
function cleanup(){run++;if(controller)controller.abort();if(resultURL)URL.revokeObjectURL(resultURL);resultURL=null;job=null;timers.forEach(clearTimeout);timers=[];video.pause();video.removeAttribute('src');video.load();if(objectURL)URL.revokeObjectURL(objectURL);objectURL=null;selectedFile=null}
function stage(name){['upload','cut','ready'].forEach((s,i)=>{const el=$('stage-'+s);const current=['upload','cut','ready'].indexOf(name);el.classList.toggle('active',i===current);el.classList.toggle('done',i<current);if(i===current)el.setAttribute('aria-current','step');else el.removeAttribute('aria-current')})}
function progress(value,title,message){$('processing-progress').value=value;$('processing-percent').textContent=value+'%';$('processing-title').textContent=title;$('processing-message').textContent=message}
let controller=null,job=null,resultURL=null;
async function runReal(){
 const generation=run;controller=new AbortController();
 const errors={worker_offline:'The processing Mac is offline. Please try again shortly.',worker_unavailable:'Processing is temporarily unavailable. Please try again later.',queue_full:'The queue is full. Please try again shortly.',rate_limited:'Too many uploads. Please try again in an hour.',storage_full:'Upload capacity is full. Please try again later.',expired:'This result has expired. Upload your recording again.'};
 const api=async(action,id='',data={})=>{
  const r=await fetch('/api/web-clips',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({action,id,data}),signal:controller.signal});
  const v=await r.json();if(!r.ok)throw Error(errors[v.error]||v.error||'Request failed. Please try again.');return v;
 };
 const stale=()=>generation!==run;
 try{
  if(selectedFile.size>512*1024*1024)throw Error('Choose a video smaller than 512 MiB.');
  stage('upload');progress(0,'Checking your video…','Maximum recording length: 5 minutes.');
  const probe=document.createElement('video');probe.preload='metadata';probe.src=objectURL;
  const duration=await new Promise((resolve,reject)=>{const t=setTimeout(()=>reject(Error('Could not read video duration.')),15000);probe.onloadedmetadata=()=>{clearTimeout(t);resolve(probe.duration)};probe.onerror=()=>{clearTimeout(t);reject(Error('Cannot read this video. Try MP4 or MOV.'))}});
  probe.removeAttribute('src');probe.load();if(stale())return;
  if(!Number.isFinite(duration)||duration<=0||duration>300)throw Error('Choose a video no longer than 5 minutes.');
  progress(0,'Uploading your video…','Keep this page open while uploading.');
  const accepted=await api('create','',{request_id:crypto.randomUUID(),size_bytes:selectedFile.size});job=accepted.id;
  const upload=await fetch(accepted.upload_url,{method:'PUT',headers:{'Content-Type':'application/octet-stream'},body:selectedFile,signal:controller.signal});
  if(!upload.ok)throw Error('Upload failed. Please try again.');
  await api('complete',job);
  if(stale())return;
  while(!stale()){
   const state=await api('status',job);
   if(state.state==='ready')break;
   if(['failed','inspection_required','cancelled','expired','no_clips'].includes(state.state))throw Error(state.state==='no_clips'?'No made baskets were found. No video was fabricated.':state.error||'Processing could not finish.');
   stage('cut');progress(0,state.state==='queued'?'Waiting in queue…':'Finding and clipping baskets…',state.state==='queued'?state.ahead+' queued ahead of you.':'Processing on the native worker. No tracer is added.');
   $('processing-progress').removeAttribute('value');$('processing-percent').textContent='';
   await new Promise(resolve=>setTimeout(resolve,3000));
  }
  if(stale())return;
  const ticket=await api('download',job);
  const download=await fetch(ticket.url,{signal:controller.signal});if(!download.ok)throw Error('Could not download the finished video.');
  const blob=await download.blob();if(stale())return;resultURL=URL.createObjectURL(blob);
  stage('ready');$('processing').hidden=true;$('result').hidden=false;video.src=resultURL;video.load();$('download-highlights').focus({preventScroll:true});
 }catch(error){if(stale()||error.name==='AbortError')return;progress(0,'Could not complete your video',error.message);$('processing-percent').textContent='';}
}
function loadFile(file){
 if(!file)return;
 if(!file.size||(!file.type.startsWith('video/')&&!/\.(mp4|mov|webm)$/i.test(file.name))){$('upload-error').textContent='Choose a non-empty video file: MP4, MOV or WebM.';$('upload-error').hidden=false;return}
 cleanup();selectedFile=file;objectURL=URL.createObjectURL(file);$('upload-error').hidden=true;
 $('filename').textContent=file.name;$('source-info').textContent=(file.size/1024/1024).toFixed(1)+' MB';
 $('tool-hero').hidden=true;$('seo-content').hidden=true;$('editor').hidden=false;$('processing').hidden=false;$('result').hidden=true;
 $('download-status').hidden=true;$('playback-error').hidden=true;$('download-highlights').disabled=false;$('download-highlights').innerHTML='Download highlights <span>↓</span>';
 window.scrollTo({top:0,behavior:'smooth'});runReal();
}
$('import').onclick=()=>$('file').click();$('file').onchange=e=>{loadFile(e.target.files[0]);e.target.value=''};
$('replace').onclick=()=>{cleanup();$('editor').hidden=true;$('tool-hero').hidden=false;$('seo-content').hidden=false;$('import').focus()};
for(const event of ['dragenter','dragover'])$('drop').addEventListener(event,e=>{e.preventDefault();$('drop').classList.add('dragging')});
$('drop').addEventListener('dragleave',e=>{if(!$('drop').contains(e.relatedTarget))$('drop').classList.remove('dragging')});
$('drop').addEventListener('drop',e=>{e.preventDefault();$('drop').classList.remove('dragging');if(e.dataTransfer.files.length>1){$('upload-error').textContent='Choose one game video at a time.';$('upload-error').hidden=false;return}loadFile(e.dataTransfer.files[0])});
window.addEventListener('dragover',e=>e.preventDefault());window.addEventListener('drop',e=>e.preventDefault());
video.addEventListener('error',()=>{if(video.getAttribute('src'))$('playback-error').hidden=false});
$('download-highlights').onclick=()=>{
 if(!resultURL)return;
 const safeName=selectedFile.name.replace(/[^a-zA-Z0-9._-]/g,'-');
 const a=document.createElement('a');a.href=resultURL;a.download='hoopcut-highlights.mp4';document.body.append(a);a.click();a.remove();
 $('download-status').textContent='Download started. Your native-cut highlight video is ready; your browser controls the save location.';$('download-status').hidden=false;
 $('download-highlights').innerHTML='Download again <span>↓</span>';
};
$('back-upload').onclick=e=>{e.preventDefault();$('import').scrollIntoView({behavior:'smooth',block:'center'});$('import').focus({preventScroll:true})};
window.addEventListener('pagehide',cleanup);

for(const el of document.querySelectorAll(".processing-note"))el.textContent="Native processing · maximum 5 minutes · no tracer.";
