"""Fetch a bounded set of real product photos for the private storefront demo."""
import json,re,urllib.request,urllib.parse,html,gzip
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
ROOT=Path(__file__).parent
HOST='https://carptravel.ru'
def get(url):
 r=urllib.request.urlopen(urllib.request.Request(url,headers={'Accept-Encoding':'gzip'}),timeout=20)
 b=r.read()
 return gzip.decompress(b) if r.headers.get('Content-Encoding')=='gzip' else b
def page(path):return get(urllib.parse.urljoin(HOST,path)).decode('utf-8')
def links(s):return list(dict.fromkeys(urllib.parse.unquote(html.unescape(x)) for x in re.findall(r'href="([^\"]+)"',s)))
selected=[(1,'rod','/catalog/udilishcha/spinningovye_udilishcha/62967/'),(2,'reel','/catalog/katushki/katushki_spinningovye/62662/'),(3,'lure','/catalog/primanki_dlya_spinninga/blesny/61794/'),(4,'rod','/catalog/udilishcha/spinningovye_udilishcha/61410/'),(5,'reel','/catalog/katushki/katushki_spinningovye/62693/'),(6,'lure','/catalog/primanki_dlya_spinninga/blesny/62059/'),(7,'rod','/catalog/udilishcha/spinningovye_udilishcha/55781/'),(8,'lure','/catalog/primanki_dlya_spinninga/blesny/61716/')]
folder=ROOT/'dist/assets/products';folder.mkdir(parents=True,exist_ok=True)
def process(entry):
 id,kind,path=entry
 print('Fetching',id,flush=True)
 try:s=page(path)
 except Exception as e:
  print('FAILED',id,path,str(e),flush=True)
  raise
 title=html.unescape(re.sub('<[^>]+>','',re.search(r'<h1[^>]*>(.*?)</h1>',s,re.S).group(1))).strip()
 price=re.search(r'itemprop="price"\s+content="([\d.]+)"',s)
 gallery=list(dict.fromkeys(re.findall(r'data-big="([^\"]+)"',s)))[:3]
 if not gallery:
  gallery=re.findall(r'<link href="([^\"]+)" itemprop="image"',s)[:1]
 if not gallery:raise RuntimeError('No product photo: '+path)
 images=[]
 for n,remote in enumerate(gallery):
  url=urllib.parse.urljoin(HOST,remote);ext=Path(urllib.parse.urlparse(url).path).suffix.lower();dest=folder/f'{id}-{n}-{Path(urllib.parse.urlparse(url).path).stem[:8]}{ext}'
  if not dest.exists():dest.write_bytes(get(url))
  images.append('assets/products/'+dest.name)
 print('Ready',id,len(images),flush=True)
 return {'id':id,'type':kind,'title':title,'source':HOST+path,'price':round(float(price.group(1))) if price else 0,'photos':images}
with ThreadPoolExecutor(max_workers=4) as pool:records=list(pool.map(process,selected))
(ROOT/'product-photos.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps([{'id':r['id'],'title':r['title'],'photos':len(r['photos'])} for r in records],ensure_ascii=True))
