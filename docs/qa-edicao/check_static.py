from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import json,xml.etree.ElementTree as ET,struct
root=Path.cwd()
class Page(HTMLParser):
 def __init__(self): super().__init__();self.ids=[];self.refs=[];self.jsons=[];self.in_json=False;self.buf='';self.labels=[];self.controls=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.append(a['id'])
  if tag=='label':self.labels.append(a.get('for'))
  if tag in ['input','textarea','select'] and a.get('type')!='hidden':self.controls.append(a.get('id'))
  for key in ['href','src','poster']:
   if key in a:self.refs.append(a[key])
  if tag=='script' and a.get('type')=='application/ld+json':self.in_json=True;self.buf=''
 def handle_data(self,data):
  if self.in_json:self.buf+=data
 def handle_endtag(self,tag):
  if tag=='script' and self.in_json:self.jsons.append(json.loads(self.buf));self.in_json=False
errors=[]
for file in ['index.html','en/index.html','edicao-de-videos/index.html','en/video-editing/index.html']:
 p=Page();p.feed(Path(file).read_text(encoding='utf-8'))
 assert len(p.ids)==len(set(p.ids)),file
 assert all(c in p.labels for c in p.controls),file
 for ref in p.refs:
  u=urlsplit(ref)
  if u.scheme or u.netloc:continue
  target=root/unquote(u.path.lstrip('/')) if u.path.startswith('/') else (root/file).parent/unquote(u.path)
  if not u.path:target=root/file
  if target.is_dir():target/= 'index.html'
  if not target.exists():errors.append((file,ref))
  elif u.fragment and target.suffix=='.html':
   t=Page();t.feed(target.read_text(encoding='utf-8'))
   if unquote(u.fragment) not in t.ids:errors.append((file,ref,'fragment'))
 assert p.jsons,file
ET.parse('sitemap.xml')
assert not errors,errors
for media in ['media/edicao/short-a.mp4','media/edicao/short-c.mp4']:
 with open(media,'rb') as f:
  atoms=[]
  while (h:=f.read(8)):
   size,kind=struct.unpack('>I4s',h);atoms.append(kind.decode())
   if size==1:size=struct.unpack('>Q',f.read(8))[0];f.seek(size-16,1)
   elif size==0:break
   else:f.seek(size-8,1)
  assert atoms.index('moov')<atoms.index('mdat'),atoms
files=['edicao-de-videos/index.html','en/video-editing/index.html','css/video-editing.css','js/video-cards.js']+[str(p).replace('\\','/') for p in Path('media/edicao').iterdir()]+['img/og/og-edicao-de-videos.jpg','img/og/og-video-editing-en.jpg']
sizes={f:Path(f).stat().st_size for f in files}
Path('docs/qa-edicao/resource-sizes.json').write_text(json.dumps(sizes,indent=2),encoding='utf-8')
print('Local links, fragments, unique IDs, labels, JSON-LD, sitemap and MP4 faststart passed.');print(json.dumps(sizes,indent=2))
