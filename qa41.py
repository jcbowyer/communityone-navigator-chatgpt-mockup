from playwright.sync_api import sync_playwright
import time,hashlib
URL='http://localhost:8000/'
pay='https://www.paypal.com/us/fundraiser/charity/5964215'
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/tmp/chromium41',headless=True,args=['--no-sandbox','--ignore-certificate-errors'])
 for w in (1440,390):
  c=b.new_context(viewport={'width':w,'height':900 if w==1440 else 844},ignore_https_errors=True)
  def route(r):
   if 'tailwindcss.min.js' in r.request.url:r.fulfill(path='/tmp/tailwind41.js',content_type='application/javascript')
   elif r.request.url.startswith(URL):r.continue_()
   else:r.abort()
  c.route('**/*',route)
  pg=c.new_page();errors=[];pg.on('pageerror',lambda e:errors.append(str(e)))
  def check(cond,msg):
   assert cond, f'{w}: {msg}';print(f'{w} PASS {msg}',flush=True)
  def load(v,as_):
   pg.goto(URL+v+'.html?as='+as_,wait_until='domcontentloaded',timeout=15000);pg.wait_for_timeout(400)
  def ev(code):return pg.evaluate(code)
  for v in ['v40-baseline','v41']:
   for a in ['guest','member']:
    load(v,a);pg.screenshot(path=f'final-{v}-{w}-{a}.png')
  load('v41','guest')
  check(ev("!state.user && document.querySelector('.local41').getBoundingClientRect().top < document.querySelector('.featured31').getBoundingClientRect().top"),'guest local decisions before national/viral')
  check(ev("!document.querySelector('#app-header a[href*=paypal]') && !document.querySelector('#app-header [data-donate-placement]')"),'no header Donate')
  check(ev("document.documentElement.scrollWidth<=innerWidth && document.querySelectorAll('.vhero input[type=search]').length===1"),'clean single-search home, no horizontal page overflow')
  # Browse first, verify record and donate only on useful record.
  pg.locator('.local41-card button').first.click()
  check(pg.locator('dialog[open] [data-donate-placement=record] a').get_attribute('href')==pay,'source-linked detail contains quiet PayPal ask')
  pg.locator('dialog[open] .vclose').click()
  # Exact town search then registration; no re-ask, no duplicate email capture.
  pg.locator('.vhero input').fill('Tuscaloosa, AL');pg.locator('.vhero form button').click();pg.wait_for_timeout(150)
  check(ev("state.searchQuery==='Tuscaloosa, AL'"),'town search works')
  pg.locator('.tools13 .follow13').filter(visible=True).first.click()
  check(ev("regTown41 && group8(regTown41)==='Tuscaloosa, AL' && !document.querySelector('#reg41-town')"),'town carried into registration')
  check(ev("document.querySelectorAll('#auth-modal input[type=email]').length===1 && !document.querySelector('#weeklyEmail13') && OAUTH_PROVIDERS.length===2"),'one email field and two optional demo providers')
  check(ev("!document.querySelector('#reg41-weekly').checked"),'unrelated registration does not subscribe')
  pg.locator('#reg41-weekly').check();pg.locator('#account11').fill('test@example.com')
  pg.screenshot(path=f'final-reg41-{w}.png')
  start=time.perf_counter();pg.locator('#form11 button[type=submit]').click()
  check(ev("state.user?.email==='test@example.com' && V.scope==='block' && chosen8().includes('Tuscaloosa, AL') && weeklyOn('weekly') && !document.querySelector('#followSetup')"),'single registration lands on populated My Block with Weekly on')
  check(time.perf_counter()-start<30,'automated registration submit under 30 seconds (not human timing)')
  check(ev("document.querySelector('.localdecision19').getBoundingClientRect().top < document.querySelector('[data-donate-placement=welcome]').getBoundingClientRect().top"),'welcome ask after first decision')
  check(pg.locator('[data-donate-placement=welcome] a').get_attribute('href')==pay,'welcome uses same verified PayPal URL')
  pg.wait_for_timeout(350);pg.screenshot(path=f'final-newmember41-{w}.png')
  pg.get_by_role('button',name='Turn off Our Town Weekly').filter(visible=True).click()
  check(ev("!weeklyOn('weekly')"),'member can turn Weekly off immediately')
  pg.get_by_text('Set My Block',exact=True).click()
  check(pg.locator('.b28setup').is_visible(),'Set My Block goes directly to location or geographic ID setup')
  pg.locator('.b28setup input').fill('010810409011000');pg.locator('.b28setup form button').click()
  check(ev("V.tract==='01081040901' && B28.block==='010810409011000'"),'one-step manual block submit saves tract and session block')
  ev("setView('feed')");check(ev("V.scope==='block'"),'Home returns to My Block')
  # Mission and adjacent capabilities still accessible.
  ev("setView('mission')");check(pg.locator('[data-donate-placement=mission] a').get_attribute('href')==pay,'Mission donation same single processor')
  ev("setView('feed')");pg.locator('.explore-home38').click();check(ev("state.view==='explore' && !!document.querySelector('.e30filter')"),'Explore data still opens')
  ev("setView('reels',{featured31:true})");check(ev("state.view==='reels' && queue8().length>0"),'viral Reels retained')
  # Guest Weekly intent, cancel, then provider uses one form and unsupported town coverage.
  ev("signOutUser()");pg.locator('.vhero .vweek button').click();check(ev("$8('reg41-weekly').checked && !state.user"),'guest Weekly opens same registration with explicit opt-in')
  pg.get_by_role('button',name='Close sign in dialog').click();check(ev("!state.user && !weeklyOn('weekly')"),'cancel creates no account/subscription')
  pg.locator('.vhero .vweek button').click();pg.locator('#reg41-town').fill('Seattle, WA');pg.wait_for_timeout(100);pg.locator('#reg41-options button').first.click()
  pg.locator('#form11 [data-provider=Google]').click()
  check(ev("state.user && V.scope==='block' && chosen8().includes('Seattle, WA') && weeklyOn('weekly') && !!document.querySelector('.coverage-gap41')"),'provider uses same registration; no-record town gets honest alternate examples')
  check(ev("Array.from(document.querySelectorAll('a[href*=\"paypal.com\"],a[href*=\"zeffy.com\"],a[href*=\"every.org\"]')).every(a=>a.href==='"+pay+"')"),'all visible donation destinations use same PayPal')
  check(not errors,'no runtime errors in scoped flows')
  c.close()
 b.close()
print('SHA256',hashlib.sha256(open('v41.html','rb').read()).hexdigest())
