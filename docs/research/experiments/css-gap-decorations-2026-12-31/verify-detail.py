from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
from io import BytesIO
import json, hashlib
p=Path(__file__).resolve().parent
core=(p/'vaelis-core-v0.3.0.css').read_bytes()
assert b'<style id="vaelis-core">\n'+core+b'\n</style>' in (p/'index.html').read_bytes()
checks=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/tmp/vaelis-gap-runtime/chromium',args=['--no-sandbox','--disable-gpu','--disable-dev-shm-usage','--single-process','--no-zygote'])
 page=b.new_page(viewport={'width':1440,'height':900})
 page.goto((p/'index.html').as_uri())
 page.locator('input[value="native"]').check()
 rect=page.evaluate("""() => {const r=e=>{let x=e.getBoundingClientRect();return {x:x.x,y:x.y,w:x.width,h:x.height}};let m=document.querySelector('#matrix'),s=document.querySelector('.sub-group');return {lead:r(m.children[0]),a:r(m.children[1]),b:r(m.children[2]),suba:r(s.children[0]),subb:r(s.children[1]),subgrid:getComputedStyle(s).gridTemplateColumns}}""")
 im=Image.open(BytesIO(page.screenshot(full_page=True))).convert('RGB')
 def near(x,y):
  return any(sum(abs(a-b) for a,b in zip(im.getpixel((int(x)+dx,int(y)+dy)),(145,135,122)))<35 for dx in range(-2,3) for dy in range(-2,3))
 a,c,lead,sa,sb=[rect[k] for k in ['a','b','lead','suba','subb']]
 gx=(a['x']+a['w']+c['x'])/2
 sx=(sa['x']+sa['w']+sb['x'])/2
 checks.append({'grid_gap_painted':near(gx,a['y']+a['h']/2),'span_not_cut':not near(gx,lead['y']+lead['h']/2),'subgrid_gap_painted':near(sx,sa['y']+sa['h']/2),'subgrid_aligned':abs(sa['x']-a['x'])<1 and abs(sb['x']-c['x'])<1,'subgrid_computed':rect['subgrid']})
 assert all(checks[0][k] for k in ['grid_gap_painted','span_not_cut','subgrid_gap_painted','subgrid_aligned']),checks
 for w in [1440,390,320]:
  page.set_viewport_size({'width':w,'height':900})
  for size in [260,380,520,800,1000]:
   page.locator('#width').fill(str(size))
   for mode in ['native','border','auto']:
    page.locator(f'input[value="{mode}"]').check()
    d=page.evaluate("""() => ({width:innerWidth,scroll:document.documentElement.scrollWidth,stage:document.querySelector('#stage').scrollWidth,stageWidth:document.querySelector('#stage').clientWidth})""")
    assert d['scroll']<=w and d['stage']<=d['stageWidth']+1,(w,size,mode,d)
   checks.append({'viewport':w,'maxWidth':size,'allModesContained':True})
 b.close()
(p/'evidence'/'detail-checks.json').write_text(json.dumps({'core_sha256':hashlib.sha256(core).hexdigest(),'checks':checks},indent=2))
print(json.dumps(checks,indent=2))
