'use strict';
// Interaction-only implementation. No requests, detection or rendering are performed.
// Developers replace runDemo() with upload/job progress and attach the rendered video
// to the result player and download action. Never ship the original-file demo as AI output.
const $=id=>document.getElementById(id),video=$('video');
let objectURL=null,selectedFile=null,run=0,timers=[];
function schedule(callback,ms){const token=run;timers.push(setTimeout(()=>{if(token===run)callback()},ms))}
function cleanup(){run++;timers.forEach(clearTimeout);timers=[];video.pause();video.removeAttribute('src');video.load();if(objectURL)URL.revokeObjectURL(objectURL);objectURL=null;selectedFile=null}
function stage(name){['upload','cut','ready'].forEach((s,i)=>{const el=$('stage-'+s);const current=['upload','cut','ready'].indexOf(name);el.classList.toggle('active',i===current);el.classList.toggle('done',i<current);if(i===current)el.setAttribute('aria-current','step');else el.removeAttribute('aria-current')})}
function progress(value,title,message){$('processing-progress').value=value;$('processing-percent').textContent=value+'%';$('processing-title').textContent=title;$('processing-message').textContent=message}
function runDemo(){
 stage('upload');progress(10,'Preparing your video…','Upload once. We handle the rest.');
 schedule(()=>{stage('cut');progress(38,'Preparing the highlight workflow…','A preview of the intended editing flow for your recording.')},650);
 schedule(()=>progress(74,'Preparing your local preview…','Your original file stays on this device throughout the demo.'),1700);
 schedule(()=>progress(100,'Ready to preview','Watch your highlight video, then download it.'),2750);
 schedule(()=>{stage('ready');$('processing').hidden=true;$('result').hidden=false;video.src=objectURL;video.load();$('download-highlights').focus({preventScroll:true})},3150);
}
function loadFile(file){
 if(!file)return;
 if(!file.size||(!file.type.startsWith('video/')&&!/\.(mp4|mov|webm)$/i.test(file.name))){$('upload-error').textContent='Choose a non-empty video file: MP4, MOV or WebM.';$('upload-error').hidden=false;return}
 cleanup();selectedFile=file;objectURL=URL.createObjectURL(file);$('upload-error').hidden=true;
 $('filename').textContent=file.name;$('source-info').textContent=(file.size/1024/1024).toFixed(1)+' MB';
 $('tool-hero').hidden=true;$('seo-content').hidden=true;$('editor').hidden=false;$('processing').hidden=false;$('result').hidden=true;
 $('download-status').hidden=true;$('playback-error').hidden=true;$('download-highlights').disabled=false;$('download-highlights').innerHTML='Download highlights <span>↓</span>';
 window.scrollTo({top:0,behavior:'smooth'});runDemo();
}
$('import').onclick=()=>$('file').click();$('file').onchange=e=>{loadFile(e.target.files[0]);e.target.value=''};
$('replace').onclick=()=>{cleanup();$('editor').hidden=true;$('tool-hero').hidden=false;$('seo-content').hidden=false;$('import').focus()};
for(const event of ['dragenter','dragover'])$('drop').addEventListener(event,e=>{e.preventDefault();$('drop').classList.add('dragging')});
$('drop').addEventListener('dragleave',e=>{if(!$('drop').contains(e.relatedTarget))$('drop').classList.remove('dragging')});
$('drop').addEventListener('drop',e=>{e.preventDefault();$('drop').classList.remove('dragging');if(e.dataTransfer.files.length>1){$('upload-error').textContent='Choose one game video at a time.';$('upload-error').hidden=false;return}loadFile(e.dataTransfer.files[0])});
window.addEventListener('dragover',e=>e.preventDefault());window.addEventListener('drop',e=>e.preventDefault());
video.addEventListener('error',()=>{if(video.getAttribute('src'))$('playback-error').hidden=false});
$('download-highlights').onclick=()=>{
 if(!selectedFile||!objectURL)return;
 const safeName=selectedFile.name.replace(/[^a-zA-Z0-9._-]/g,'-');
 const a=document.createElement('a');a.href=objectURL;a.download='hoopcut-demo-original-'+safeName;document.body.append(a);a.click();a.remove();
 $('download-status').textContent='Download started. This demo saves an unchanged copy of your original file; your browser controls the save location.';$('download-status').hidden=false;
 $('download-highlights').innerHTML='Download again <span>↓</span>';
};
$('back-upload').onclick=e=>{e.preventDefault();$('import').scrollIntoView({behavior:'smooth',block:'center'});$('import').focus({preventScroll:true})};
window.addEventListener('pagehide',cleanup);
