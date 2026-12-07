"""Local clean-URL preview with production assets; no deployment required."""
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlsplit,unquote
import argparse
ROOT=Path(__file__).resolve().parents[1]
class Handler(SimpleHTTPRequestHandler):
 def __init__(self,*args,**kwargs):super().__init__(*args,directory=str(ROOT),**kwargs)
 def do_GET(self):
  path=unquote(urlsplit(self.path).path)
  if path=='/':self.path='/studio/equipment.html'
  elif not Path(path).suffix:
   if (ROOT/(path.lstrip('/')+'.html')).is_file():self.path=path+'.html'
  local=(ROOT/self.path.lstrip('/').split('?')[0]).resolve()
  if not local.is_relative_to(ROOT) or any(p.startswith('.') for p in local.relative_to(ROOT).parts) or any(p in ['node_modules','production','content','server','scripts','tests','lib','api'] for p in local.relative_to(ROOT).parts):
   self.send_error(404);return
  super().do_GET()
 def end_headers(self):self.send_header('Cache-Control','no-store');super().end_headers()
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--port',default=8859,type=int);args=p.parse_args()
 print(f'Preview http://127.0.0.1:{args.port}/studio/equipment',flush=True)
 ThreadingHTTPServer(('127.0.0.1',args.port),Handler).serve_forever()
