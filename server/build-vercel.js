import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
execFileSync('python3',[fileURLToPath(new URL('../scripts/build_court_tools.py',import.meta.url))],{stdio:'inherit'});
execFileSync('python3',[fileURLToPath(new URL('../scripts/build_videos.py',import.meta.url)),fileURLToPath(new URL('../',import.meta.url))],{stdio:'inherit'});
execFileSync('python3',[fileURLToPath(new URL('../scripts/build_homecourt.py',import.meta.url))],{stdio:'inherit'});
execFileSync('python3',[fileURLToPath(new URL('../scripts/build_shot_tracer.py',import.meta.url))],{stdio:'inherit'});
execFileSync('python3',[fileURLToPath(new URL('../scripts/build_studio_equipment.py',import.meta.url))],{stdio:'inherit'});
execFileSync('python3',[fileURLToPath(new URL('../scripts/build_studio_indexing.py',import.meta.url))],{stdio:'inherit'});
execFileSync('python3',[fileURLToPath(new URL('../scripts/build_studio_clips.py',import.meta.url))],{stdio:'inherit'});
// Public assets only. Server source, tests, credentials and SQL never enter the static output.
import {readdir,cp,mkdir,rm} from 'node:fs/promises';
import {constants as fsConstants} from 'node:fs';
const root=new URL('../',import.meta.url);const out=new URL('../dist/',import.meta.url);await rm(out,{recursive:true,force:true});await mkdir(out,{recursive:true});
const directories=new Set(['assets','blog','demo','templates','tools','videos','homecourt','shot-tracer','studio','p']);
for(const entry of await readdir(root,{withFileTypes:true})){
 if((entry.isDirectory()&&directories.has(entry.name))||(entry.isFile()&&/\.(html|xml|txt|ico|svg|png|webmanifest)$/.test(entry.name)))await cp(new URL(entry.name,root),new URL(entry.name,out),{recursive:true,mode:fsConstants.COPYFILE_FICLONE});
}
console.log('Static output ready; /api/comments is bundled separately by Vercel.');
const {buildAttribution}=await import('./build-attribution.js');
await buildAttribution(out);
