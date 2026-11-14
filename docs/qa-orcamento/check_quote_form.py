"""Local-only QA. Every Formspree request is intercepted; never sends live messages."""
import http.server,json,re,subprocess,threading
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'docs/qa-orcamento'
class Quiet(http.server.SimpleHTTPRequestHandler):
 def __init__(self,*a,**kw):super().__init__(*a,directory=str(ROOT),**kw)
 def log_message(self,*a):pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),Quiet)
server.daemon_threads=True
threading.Thread(target=server.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{server.server_port}'
results=[]
# Only the form and its new script reference may change in either landing page.
for path in ['edicao-de-videos/index.html','en/video-editing/index.html']:
 before=subprocess.check_output(['git','show','main:'+path],cwd=ROOT).decode('utf-8')
 after=(ROOT/path).read_text(encoding='utf-8')
 strip=lambda s:re.sub(r'<form\b.*?</form>','FORM',s,flags=re.S).replace('<script src="/js/quote-form.js?v=20261114" defer></script>','')
 assert strip(before)==strip(after),path
try:
 with sync_playwright() as pw:
  browser=pw.chromium.launch()
  for lang,path in [('pt','/edicao-de-videos/'),('en','/en/video-editing/')]:
   for width in [375,768,1440]:
    context=browser.new_context(viewport={'width':width,'height':950})
    page=context.new_page();errors=[];posts=[];held=[];mode={'value':'ok'}
    page.on('pageerror',lambda e:errors.append(str(e)))
    def intercept(route):
     url=route.request.url
     if 'formspree.io' in url:
      assert url=='https://formspree.io/f/xnppdwep' and route.request.method=='POST'
      posts.append(route.request.post_data)
      if mode['value']=='hold':held.append(route)
      elif mode['value']=='network':route.abort('failed')
      else:
       code=200 if mode['value']=='ok' else int(mode['value'])
       route.fulfill(status=code,content_type='application/json',body='{"ok":true}' if code==200 else '{"errors":[{"message":"Simulated rejection"}]}')
     elif url.startswith(base) or any(url.startswith(u) for u in ['https://fonts.googleapis.com/','https://fonts.gstatic.com/','https://unpkg.com/']):route.continue_()
     else:route.abort()
    context.route('**/*',intercept)
    assert page.goto(base+path,wait_until='networkidle').status==200
    form=page.locator('#quote-form');button=form.locator('button[type=submit]');status=form.locator('.form-status')
    assert form.get_attribute('action')=='https://formspree.io/f/xnppdwep'
    assert form.locator('[required]').count()==2
    assert page.locator('#contact-form').count()==0
    assert page.locator('video').count()==2
    assert not page.evaluate('document.documentElement.scrollWidth > innerWidth')
    # Labels/descriptions and unique IDs.
    assert page.evaluate('''()=>{const ids=[...document.querySelectorAll('[id]')].map(e=>e.id);return new Set(ids).size===ids.length}''')
    for field in form.locator('[data-quote-field]').all():
     fid=field.get_attribute('id');assert form.locator(f'label[for="{fid}"]').count()==1
     for aid in field.get_attribute('aria-describedby').split():assert page.locator('#'+aid).count()==1
    page.emulate_media(reduced_motion='reduce')
    capture_style=page.add_style_tag(content='.header { visibility: hidden !important; }')
    page.set_viewport_size({'width':width,'height':1800})
    form.scroll_into_view_if_needed()
    page.wait_for_timeout(150)
    form.screenshot(path=str(OUT/f'{lang}-{width}.png'))
    capture_style.evaluate('(e)=>e.remove()')
    page.set_viewport_size({'width':width,'height':950})
    page.emulate_media(reduced_motion='no-preference')
    button.click();assert len(posts)==0;assert page.locator('#qf-name').evaluate('(e)=>e===document.activeElement')
    page.locator('#qf-name').fill('   ');page.locator('#qf-email').fill('not-an-email');button.click();assert len(posts)==0
    assert page.locator('#qf-name').get_attribute('aria-invalid')=='true'
    assert page.locator('#qf-email').get_attribute('aria-invalid')=='true'
    page.locator('#qf-name').fill('QA Local');page.locator('#qf-email').fill('qa@example.invalid')
    page.locator('#qf-reference').fill('javascript:alert(1)');button.click();assert len(posts)==0
    assert page.locator('#qf-reference').get_attribute('aria-invalid')=='true'
    page.locator('#qf-reference').fill('')
    page.locator('#qf-message').evaluate('(e)=>e.value="a".repeat(3001)');button.click();assert len(posts)==0
    page.locator('#qf-message').fill('')
    page.locator('#qf-gotcha').evaluate('(e)=>e.value="bot"');button.click();assert len(posts)==0
    page.locator('#qf-gotcha').evaluate('(e)=>e.value=""')
    # Both required fields alone are sufficient, and pending sends cannot be repeated.
    mode['value']='hold';button.click();page.wait_for_function('document.querySelector("#quote-form").getAttribute("aria-busy")==="true"')
    assert button.is_disabled();assert not status.is_visible();assert len(posts)==1
    page.evaluate('document.querySelector("#quote-form").dispatchEvent(new Event("submit",{cancelable:true}))')
    assert len(posts)==1
    held.pop().fulfill(status=200,content_type='application/json',body='{"ok":true}')
    page.locator('.form-status.success').wait_for();assert not button.is_disabled()
    assert page.locator('#qf-name').input_value()==''
    assert status.evaluate('(e)=>e===document.activeElement')
    # Same accepted payload is blocked only in this page's memory.
    page.locator('#qf-name').fill('QA Local');page.locator('#qf-email').fill('qa@example.invalid');button.click()
    assert len(posts)==1;assert 'info' in status.get_attribute('class')
    # All optional values survive rejected/network requests and reach the mock on retry.
    page.locator('#qf-reference').fill('https://example.invalid/channel')
    page.locator('#qf-content_type').select_option(index=1)
    page.locator('#qf-quantity').select_option(label='3–5')
    page.locator('#qf-engagement').select_option(index=2)
    page.locator('#qf-message').fill('Oi' if lang=='pt' else 'Hi')
    for failure in ['network','422','429','500','403']:
     mode['value']=failure;before=len(posts);button.click();page.locator('.form-status.error').wait_for()
     assert len(posts)==before+1
     assert page.locator('#qf-reference').input_value()=='https://example.invalid/channel'
     assert page.locator('#qf-message').input_value() in ['Oi','Hi']
     assert not button.is_disabled();assert status.locator('a[href="mailto:felipefroes.dev@gmail.com"]').count()==1
    mode['value']='ok';button.click();page.locator('.form-status.success').wait_for()
    payload=posts[-1]
    assert all(f'name="{key}"' in payload for key in ['name','email','reference','content_type','quantity','engagement','message','source','language','_subject','_gotcha'])
    assert path in payload and '3–5' in payload and 'https://example.invalid/channel' in payload
    assert 'name="status"' not in payload and 'name="_autoresponse"' not in payload
    assert not errors,errors
    assert not page.evaluate('document.documentElement.scrollWidth > innerWidth')
    results.append({'lang':lang,'width':width,'empty_invalid_valid':True,'optional_message':True,'honeypot':True,'pending_double_submit':True,'in_memory_duplicate':True,'network_422_429_500_403_retry':True,'correct_payload':True,'no_overflow':True,'errors':errors,'real_submissions':0})
    context.close()
   # Timeout: no automatic retry, uncertain receipt message, input retained.
   context=browser.new_context();context.add_init_script('const originalTimeout=window.setTimeout;window.setTimeout=(fn,ms,...args)=>originalTimeout(fn,ms===20000?100:ms,...args)')
   page=context.new_page();timeout_posts=[];timeout_routes=[]
   def timeout_route(route):timeout_posts.append(route.request.url);timeout_routes.append(route)  # Pending until AbortController fires.
   context.route('**/formspree.io/**',timeout_route)
   page.goto(base+path)
   page.locator('#qf-name').fill('Timeout QA');page.locator('#qf-email').fill('qa@example.invalid');page.locator('.form-submit').click()
   page.locator('.form-status.error').wait_for();assert len(timeout_posts)==1;assert page.locator('#qf-name').input_value()=='Timeout QA'
   assert not page.locator('.form-submit').is_disabled()
   for route in timeout_routes:route.abort()
   context.close()
   # Native no-JS fallback retains required fields and sends to the same backend; do not submit.
   context=browser.new_context(java_script_enabled=False);context.route('**/formspree.io/**',lambda route:route.abort())
   page=context.new_page();page.goto(base+path)
   assert page.locator('#quote-form').get_attribute('novalidate') is None
   assert page.locator('#quote-form [required]').count()==2
   assert page.locator('noscript').is_visible()
   context.close()
  # Main home behavior is deliberately unchanged.
  for path in ['/','/en/']:
   context=browser.new_context();context.route('**/formspree.io/**',lambda route:route.abort())
   page=context.new_page();page.goto(base+path)
   assert page.locator('#contact-form').count()==1 and page.locator('#cf-message').get_attribute('required') is not None
   context.close()
  browser.close()
 (OUT/'results.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
 print('PASS: PT/EN 375/768/1440; validation, payload, duplicate clicks, honeypot, success, errors, retry, no-JS, unchanged sections/home. No live messages.')
finally:server.shutdown();server.server_close()
