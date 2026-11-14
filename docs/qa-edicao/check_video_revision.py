from pathlib import Path
from playwright.sync_api import sync_playwright
import json
out=Path('docs/qa-edicao/revisao-videos-redes');out.mkdir(exist_ok=True)
results=[]
with sync_playwright() as p:
 browser=p.chromium.launch()
 for lang,path in [('pt','/edicao-de-videos/'),('en','/en/video-editing/')]:
  for width in [375,768,1440]:
   context=browser.new_context(viewport={'width':width,'height':900},device_scale_factor=1)
   context.route('**/formspree.io/**',lambda route:route.abort())
   page=context.new_page();requests=[];errors=[]
   page.on('request',lambda r:requests.append(r.url));page.on('pageerror',lambda e:errors.append(str(e)))
   assert page.goto('http://127.0.0.1:8879'+path,wait_until='networkidle').status==200
   assert not [u for u in requests if '.mp4' in u]
   assert page.locator('video').count()==2
   assert not page.evaluate('document.documentElement.scrollWidth > innerWidth')
   assert 'remotion' not in page.locator('body').inner_text().lower()
   expected=['Ecos do Olimpo — Edição Dinâmica','Máquina de Estados — Edição Educativa'] if lang=='pt' else ['Ecos do Olimpo — Dynamic Editing','State Machines — Educational Editing']
   assert page.locator('.work-copy h3').all_text_contents()==expected
   links=page.locator('.social-work-link');assert links.count()==3
   for link,url in zip(links.all(),['https://www.youtube.com/@FZFDev/shorts','https://www.instagram.com/fzfdev/reels/','https://www.tiktok.com/@pheuk_gamedev']):
    assert link.get_attribute('href')==url and link.get_attribute('target')=='_blank'
    assert 'noopener' in link.get_attribute('rel')
    assert link.locator('i').evaluate('(e)=>getComputedStyle(e,"::before").content') not in ['none','normal','""']
   page.evaluate("async()=>{for(const img of document.images){img.loading='eager';await img.decode();}}")
   page.screenshot(path=str(out/f'{lang}-{width}.png'),full_page=True)
   page.locator('#social-work').screenshot(path=str(out/f'{lang}-redes-{width}.png'))
   page.locator('.work-feature').nth(1).screenshot(path=str(out/f'{lang}-video-c-{width}.png'))
   for i,v in enumerate(page.locator('video').all()):
    v.scroll_into_view_if_needed()
    ratio=v.evaluate('(v)=>v.getBoundingClientRect().width/v.getBoundingClientRect().height')
    assert abs(ratio-9/16)<0.002
    assert v.get_attribute('controls') is not None and v.get_attribute('playsinline') is not None
    v.evaluate('(v)=>v.play()')
    page.wait_for_function('(i)=>document.querySelectorAll("video")[i].currentTime>0.5',arg=i)
    assert v.evaluate('(v)=>v.videoWidth===1080 && v.videoHeight===1920 && !v.error')
    page.locator('.footer').scroll_into_view_if_needed();page.wait_for_function('(i)=>document.querySelectorAll("video")[i].paused',arg=i)
   # A play event from the second player must also pause the first, independently of scrolling.
   assert page.evaluate('''()=>{const [a,b]=document.querySelectorAll('video');let paused=false;const original=a.pause;a.pause=()=>{paused=true;original.call(a)};b.dispatchEvent(new Event('play'));a.pause=original;return paused}''')
   assert not errors,errors
   results.append({'language':lang,'width':width,'players':2,'playback_both':True,'ratio_9_16':True,'no_initial_mp4':True,'pause_offscreen':True,'one_at_a_time':True,'social_links':3,'no_public_remotion':True,'errors':errors})
   context.close()
 browser.close()
(out/'results.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
print('PASS: 2 players, 3 social links, PT/EN at 375/768/1440, no initial MP4 requests.')
