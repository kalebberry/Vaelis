from pathlib import Path
from playwright.sync_api import sync_playwright
import json, os
p=Path(__file__).resolve().parent
out=p/'evidence';out.mkdir(exist_ok=True)
results=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/tmp/vaelis-gap-runtime/chromium',headless=True,args=['--no-sandbox','--disable-gpu','--disable-dev-shm-usage','--single-process','--no-zygote'])
 page=b.new_page(viewport={'width':1440,'height':900},device_scale_factor=1)
 for w in [1440,1024,768,390,320]:
  page.set_viewport_size({'width':w,'height':900})
  errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.goto((p/'index.html').as_uri())
  support=page.evaluate("""() => ({row:CSS.supports('row-rule','1px solid red'),column:CSS.supports('column-rule','1px solid red'),subgrid:CSS.supports('grid-template-columns','subgrid'),break:CSS.supports('rule-break','intersection')})""")
  for mode in ['native','border']:
   page.locator(f'input[value="{mode}"]').check()
   if w in [1440,390]:page.screenshot(path=str(out/f'{mode}-{w}.png'),full_page=True)
   data=page.evaluate("""() => {let ids=['stage','matrix','sub-parent','flex-demo'];let sizes={};for(let id of ids){let e=document.getElementById(id),r=e.getBoundingClientRect(),s=getComputedStyle(e);sizes[id]={width:Math.round(r.width),scroll:e.scrollWidth,columns:s.gridTemplateColumns,rowRule:s.getPropertyValue('row-rule'),columnRule:s.getPropertyValue('column-rule')}}return {viewport:innerWidth,document:document.documentElement.scrollWidth,sizes,status:document.querySelector('#status').textContent}}""")
   results.append({'width':w,'mode':mode,'support':support,**data,'errors':errors.copy()})
   assert data['document']<=w,(w,mode,data)
   assert all(x['scroll']<=x['width']+1 for x in data['sizes'].values()),(w,mode,data)
   assert not errors,errors
  # Keyboard navigation and native range interaction
  page.locator('input[value="border"]').focus();page.keyboard.press('ArrowLeft')
  assert page.locator('input[value="native"]').is_checked()
  page.locator('#width').focus();page.keyboard.press('ArrowLeft')
  assert page.locator('#width').input_value()=='990'

 b.close()
(out/'verification.json').write_text(json.dumps(results,indent=2))
print(json.dumps(results[:2],indent=2))
