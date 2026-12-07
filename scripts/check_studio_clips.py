from pathlib import Path
import re,subprocess,hashlib
from build_studio_clips import REQUIRED,Page,upgrade,build
root=Path(__file__).resolve().parents[1]
pages=list((root/'studio').glob('*.html'))
def git(*a):return subprocess.check_output(['git','-c','safe.directory='+str(root),*a],cwd=root).decode()
def meta(s):return re.findall(r'<title>.*?</title>|<meta\b[^>]*(?:name="description"|property="og:)[^>]*>|<link\b[^>]*rel="canonical"[^>]*>',s)
for p in pages:
 s=p.read_text();old=git('show','HEAD:'+str(p.relative_to(root)))
 assert meta(s)==meta(old),p
 assert upgrade(s)==s,p
 assert not (REQUIRED-Page(s).ids),p
 assert 'equipment-workspace.js' not in s and 'basketball-clips-live.js' not in s,p
 built=(root/'dist'/p.relative_to(root)).read_text();assert not (REQUIRED-Page(built).ids) and 'clipping-workspace.js?v=native-clips-20261208' in built,p
before={p:hashlib.sha256(p.read_bytes()).hexdigest() for p in pages}
assert build(root)==len(pages)
assert all(hashlib.sha256(p.read_bytes()).hexdigest()==h for p,h in before.items())
js=(root/'assets/studio/clipping-workspace.js').read_text();assert "api('create'" in js and 'runDemo' not in js
print('PASS:',len(pages),'pages; metadata unchanged; required IDs; real controller; dist parity; idempotent regeneration')
