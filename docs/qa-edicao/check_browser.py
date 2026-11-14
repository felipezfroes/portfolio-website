from playwright.sync_api import sync_playwright
from pathlib import Path
import json
out=Path('docs/qa-edicao'); results=[]
with sync_playwright() as p:
 browser=p.chromium.launch()
 for lang,path in [('pt','/edicao-de-videos/'),('en','/en/video-editing/')]:
  for width in [375,768,1440]:
   context=browser.new_context(viewport={'width':width,'height':900},device_scale_factor=1)
   page=context.new_page(); errors=[]; requests=[]
   page.on('pageerror',lambda e:errors.append(str(e)))
   page.on('request',lambda r:requests.append(r.url))
   page.route('**/formspree.io/**',lambda route:route.fulfill(status=200,content_type='application/json',body='{"ok":true}'))
   page.goto('http://127.0.0.1:8879'+path,wait_until='networkidle')
   initial_requests=list(requests)
   page.evaluate("async () => { for (const img of document.querySelectorAll('img[loading=lazy]')) {img.loading='eager'; await img.decode();} }")
   page.screenshot(path=str(out/f'{lang}-{width}.png'),full_page=True)
   result={'language':lang,'width':width,'overflow':page.evaluate('document.documentElement.scrollWidth > innerWidth'),'errors':errors,'initial_video_requests':[r for r in initial_requests if '.mp4' in r],'resources':page.evaluate('performance.getEntriesByType("resource").map(r=>({name:r.name,transferSize:r.transferSize,encodedBodySize:r.encodedBodySize}))'),'subject':page.locator('#cf-subject').input_value(),'extras_visible':page.locator('#cf-extra').is_visible()}
   assert not result['overflow'],result
   assert not errors,errors
   assert not result['initial_video_requests']
   assert result['extras_visible']
   results.append(result)
   context.close()
 # Interaction checks: all remote submissions are mocked before navigation.
 interactions=[]
 for lang,path in [('pt','/edicao-de-videos/'),('en','/en/video-editing/')]:
  context=browser.new_context(viewport={'width':1440,'height':900})
  page=context.new_page(); posts=[]; response={'status':200}
  def mock(route):
   posts.append(route.request.post_data)
   route.fulfill(status=response['status'],content_type='application/json',body='{"ok":true}' if response['status']==200 else '{"errors":[{"message":"QA simulated failure"}]}')
  context.route('**/formspree.io/**',mock)
  page.goto('http://127.0.0.1:8879'+path,wait_until='networkidle')
  page.keyboard.press('Tab'); assert page.locator('.skip-link').evaluate('(el)=>el===document.activeElement')
  page.keyboard.press('Enter'); assert page.evaluate('location.hash')=='#conteudo'
  page.locator('summary').first.focus();page.keyboard.press('Enter'); assert page.locator('details').first.get_attribute('open') is not None
  v=page.locator('video').first;v.scroll_into_view_if_needed()
  v.evaluate('(v)=>v.play()');page.wait_for_function('document.querySelector("video").currentTime > 0.5')
  assert v.evaluate('(v)=>v.videoWidth')==1080
  page.locator('#contact-form').scroll_into_view_if_needed()
  page.wait_for_function('document.querySelector("video").paused')
  page.locator('.form-submit').click(); assert page.locator('#cf-name').get_attribute('aria-invalid')=='true';assert not posts
  def fill():
   page.locator('#cf-name').fill('QA Local')
   page.locator('#cf-email').fill('qa@example.invalid')
   page.locator('#cf-message').fill('Local intercepted test. No delivery.')
   page.locator('#cf-reference').fill('https://example.invalid/channel')
   page.locator('#cf-deadline').fill('To be agreed')
  fill();page.locator('.form-submit').click();page.locator('.form-status.success').wait_for()
  assert len(posts)==1 and 'example.invalid/channel' in posts[0] and 'To be agreed' in posts[0]
  assert page.locator('#cf-subject option:checked').get_attribute('data-key')=='video'
  fill();response['status']=500;page.locator('.form-submit').click();page.locator('.form-status.error').wait_for();assert len(posts)==2
  page.screenshot(path=str(out/f'{lang}-form-error.png'))
  response['status']=200;page.locator('#cf-gotcha').evaluate('(el)=>el.value="bot"');page.locator('.form-submit').click();page.wait_for_timeout(200);assert len(posts)==2
  page.locator('#cf-gotcha').evaluate('(el)=>el.value=""')
  # Language switch resolves the equivalent landing page.
  target='/en/video-editing/' if lang=='pt' else '/edicao-de-videos/'
  page.locator('.nav-actions .lang-switch a[href="'+target+'"]').click();page.wait_for_url('**'+target)
  interactions.append({'language':lang,'playback':True,'pause_offscreen':True,'keyboard':True,'form_validation':True,'mock_success':True,'mock_failure':True,'honeypot':True,'language_switch':True,'real_messages_sent':0})
  context.close()
 # Home integration and query preselection, both languages, mobile and desktop.
 for lang,path,param in [('pt','/','assunto'),('en','/en/','topic')]:
  for width in [375,1440]:
   context=browser.new_context(viewport={'width':width,'height':900});context.route('**/formspree.io/**',lambda route:route.abort())
   page=context.new_page();page.goto('http://127.0.0.1:8879'+path+'?'+param+'=video',wait_until='networkidle')
   assert page.locator('#cf-subject option:checked').get_attribute('data-key')=='video'
   assert page.locator('#cf-extra').is_visible()
   assert not page.evaluate('document.documentElement.scrollWidth > innerWidth')
   section=page.locator('#services' if lang=='en' else '#servicos');section.scroll_into_view_if_needed();page.screenshot(path=str(out/f'home-{lang}-{width}.png'))
   assert section.locator('a[href="'+('/en/video-editing/' if lang=='en' else '/edicao-de-videos/')+'"]').count()==1
   context.close()
 # No-JS fallback and reduced motion remain usable.
 context=browser.new_context(java_script_enabled=False,viewport={'width':375,'height':900});page=context.new_page();page.goto('http://127.0.0.1:8879/edicao-de-videos/')
 assert page.locator('#cf-extra').is_visible();assert page.locator('#contact-form').get_attribute('action').startswith('mailto:');context.close()
 context=browser.new_context(reduced_motion='reduce');page=context.new_page();page.goto('http://127.0.0.1:8879/edicao-de-videos/')
 assert page.locator('.orb').first.evaluate('(el)=>getComputedStyle(el).animationName')=='none';context.close()
 (out/'interaction-results.json').write_text(json.dumps(interactions,indent=2),encoding='utf-8')
 browser.close()
(out/'browser-results.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8')
print('Six responsive captures and initial-load checks passed.')
