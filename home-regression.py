"""Validate the previous version and candidate on two widths. Install Playwright and Chromium first."""
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import urljoin, urlparse, parse_qs
from playwright.sync_api import sync_playwright

REVIEW=json.loads(Path(__file__).with_name('home-review.json').read_text())
TOPICS=[r[0] for r in REVIEW]

def page_at(page,url,who):
    page.goto(url+'?as='+who)
    page.wait_for_selector('#view-root main')

def click(page,selector):
    page.locator(selector).filter(visible=True).first.click()

def above(page,selector):
    el=page.locator(selector).first
    box=el.bounding_box() if el.is_visible() else None
    return bool(box and box['y']>=0 and box['y']+box['height']<=page.viewport_size['height']-55)

def layout_ok(page):
    return page.evaluate('document.documentElement.scrollWidth<=innerWidth')

def guest_checks(page,url,simulate=False):
    page_at(page,url,'guest')
    def landing():
        return {
          'banner':above(page,'.vhero h1') and page.locator('.vhero h1').inner_text()=='What is your local government deciding?' and page.locator('.vhero img:visible').evaluate_all('a=>a.some(i=>i.naturalWidth>0)'),
          'mission':'A nonprofit, nonpartisan navigator for your local government.' in page.locator('body').inner_text() and page.get_by_text('Our mission',exact=False).first.is_visible(),
          'search':above(page,'.vhero input') and page.locator('input:visible:not([type=range])').count()==1,
          'weekly':above(page,'.vhero .vweek button'),
          'discussion':above(page,'.vvoices') and 'What are people talking about?' in page.locator('.vvoices').inner_text() and page.locator('.vvoices').get_attribute('href')=='#voices',
          'no irrelevant cards':page.locator('.local13,.vstory,.vquotes,.vtiles').count()==0,
          'topic links':page.locator('.topics17 button:visible').evaluate_all('a=>a.map(b=>b.dataset.topic)')==TOPICS,
          'layout':layout_ok(page),
        }
    result=landing()
    if simulate:
        for css,field in [('.vhero','banner'),('.vvoices','discussion'),('.topics17 button','topic links')]:
            el=page.locator(css).first
            old=el.evaluate("""e=>{const old=e.outerHTML;if(e.matches('button')){e.textContent='Unrelated headline';e.dataset.topic='Unrelated headline';}else e.style.display='none';return old}""")
            assert not landing()[field],field
            el.evaluate('(e,s)=>e.outerHTML=s',old)
        page.locator('main').evaluate("e=>e.insertAdjacentHTML('beforeend','<article class=vstory>Random unrelated local news</article>')")
        assert not landing()['no irrelevant cards']
        page.locator('main .vstory').evaluate('e=>e.remove()')
        print('Rejected missing banner, missing discussion, changed topic and unrelated story')
    click(page,'.vvoices')
    articles=page.locator('.voices16 article')
    result['reviewed discussions']=articles.count()==3 and page.locator('.listen16 q').all_text_contents()==[r[1] for r in REVIEW] and articles.locator('small').all_text_contents()==[r[0]+' · '+r[2] for r in REVIEW] and articles.locator('.record16:visible').count()==3
    records=[]
    for i,(_,_,_,video,second) in enumerate(REVIEW):
        btn=page.locator('.listen16').nth(i)
        if not btn.is_visible():break
        btn.click()
        src=urlparse(page.locator('#sourcePlayer[open] iframe').get_attribute('src'))
        records.append(src.path=='/embed/'+video and parse_qs(src.query).get('start')==[str(second)])
        click(page,'#sourcePlayer button')
    result['recordings']=len(records)==3 and all(records)
    return result

def member_checks(page,url,simulate=False,baseline=False):
    page_at(page,url,'member')
    def landing():
        return {
            'personalized':page.locator('.member17 h1').first.is_visible() and 'Tuscaloosa' in page.locator('.member17 h1').inner_text(),
            'one search':above(page,'.membersearch17 input') and page.locator('input:visible:not([type=range])').count()==1,
            'no irrelevant cards':page.locator('.vstory,.vquotes,.vtiles').count()==0,
            'weekly secondary':page.locator('.weekly17 .vweek button:visible').count()==1,
            'discussion':page.locator('.member17 .vvoices').is_visible(), # V20 candidate: existing link remains, local decision takes priority; manual quality review required
            'layout':layout_ok(page),
        }
    result=landing()
    result.update({'scoped meetings':False,'weekly toggle':False,'decisions available':False,'town and profile':False})
    if not page.locator('.member17').is_visible():return result
    if simulate:
        page.locator('main').evaluate("e=>e.insertAdjacentHTML('beforeend','<article class=vstory>Unrelated decision</article>')")
        assert not landing()['no irrelevant cards']
        page.locator('main .vstory').evaluate('e=>e.remove()')
        print('Rejected unrelated story on member landing')
    click(page,'.membersearch17 button')
    rows=page.locator('.vnarrow .vrow:visible').all_text_contents()
    result['scoped meetings']=bool(rows) and all('Tuscaloosa, AL' in r for r in rows) and 'Meetings in Tuscaloosa' in page.locator('.vnarrow h1').inner_text()
    click(page,'.vnarrow>button')
    page.fill('.membersearch17 input','Flock')
    click(page,'.membersearch17 button')
    result['scoped meetings'] &= page.locator('.vnarrow .vrow:visible').count()==0
    page.get_by_role('button',name='Search all towns').click()
    result['scoped meetings'] &= page.locator('.vnarrow .vrow:visible').count()>0
    click(page,'.vnarrow>button')
    before=page.locator('.weekly17 .vweek button').inner_text()
    click(page,'.weekly17 .vweek button')
    after=page.locator('.weekly17 .vweek button').inner_text()
    click(page,'.weekly17 .vweek button')
    result['weekly toggle']=before!=after and page.locator('.weekly17 .vweek button').inner_text()==before
    click(page,'.memberlinks17 button')
    result['decisions available']=page.locator('.vstory:visible').count()>0 and page.locator('.vfilters').is_visible()
    click(page,'.memberback17')
    page.get_by_role('button',name='My Town',exact=True).filter(visible=True).first.click()
    town=page.locator('.vstory').first.is_visible()
    page.get_by_role('button',name='Home',exact=True).filter(visible=True).first.click()
    profile=page.locator('#mobile-auth-slot>button:visible,#desktop-auth-slot>button:visible').first
    result['town and profile']=town and page.locator('.member17').is_visible() and profile.is_visible()
    profile.click()
    click(page,'[onclick="signOutUser()"]')
    assert page.locator('.vhero h1').inner_text()=='What is your local government deciding?'
    return result

def guest_flows(page,url):
    page_at(page,url,'guest')
    click(page,'.topics17 button')
    assert page.locator('.voices16 article').count()==3
    click(page,'.vnarrow>button')
    page.fill('.vhero input','Auburn')
    click(page,'.vhero form button')
    assert page.locator('.tools13').first.is_visible()
    click(page,'.tools13 .follow13')
    assert page.locator('#account11').is_visible()
    click(page,'[aria-label="Close sign in dialog"]')
    click(page,'.vnarrow>button')
    click(page,'.vhero .vweek button')
    assert page.locator('#weeklyEmail13').is_visible()
    click(page,'.vclose')

def block_checks(page,url):
    page_at(page,url,'guest')
    assert page.locator('.blockentry18').count()==0
    page.goto(url+'?as=guest#block')
    assert page.locator('.block18 h1').inner_text()=='My Block'
    assert page.locator('.blockquestions18').count()==0
    assert page.get_by_role('button',name='Sign in / Register',exact=True).filter(visible=True).count()>=1
    page_at(page,url,'member')
    assert above(page,'.membersearch17 input')
    assert above(page,'.blockentry18')
    click(page,'.blockentry18')
    assert page.locator('.block18 h1').inner_text()=='My Block'
    assert page.locator('.blockquestion18').count()==5
    assert 'Tuscaloosa, AL' in page.locator('.blocktown18').inner_text()
    assert page.locator('.blockrecord18').count()==0
    assert 'No address saved' in page.locator('.blockloc18').inner_text()
    assert layout_ok(page)
    for i in range(5):
        q=page.locator('.blockquestion18').nth(i)
        q.locator('summary').click()
        assert q.locator('a:visible').count()>=1
        assert all(a.startswith('https://') for a in q.locator('a:visible').evaluate_all('a=>a.map(x=>x.href)'))
        q.locator('summary').click()
    before=page.evaluate("localStorage.getItem('nav8tract')")
    page.get_by_role('button',name='Preview an example block in Auburn').click()
    assert 'Example block · Auburn, AL' in page.locator('.blockexample18').inner_text()
    assert page.locator('.blockrecord18').count()==2
    rows=page.locator('.blockrecord18').all_text_contents()
    assert all('Auburn, AL' in row for row in rows)
    assert any('Kroger' in row for row in rows)
    assert any('Noble Hall' in row for row in rows)
    assert page.evaluate("localStorage.getItem('nav8tract')")==before
    page.get_by_role('button',name='Exit example').click()
    assert page.locator('.blockexample18').count()==0
    assert page.locator('.blockrecord18').count()==0
    page.get_by_role('button',name='Set location',exact=True).click()
    page.locator('.blockmanual18 summary').click()
    page.get_by_role('textbox',name='Census tract GEOID').fill('01081040901')
    page.get_by_role('button',name='Save tract').click()
    assert page.locator('.blockrecord18').count()==2
    assert page.evaluate("localStorage.getItem('nav8tract')")=='01081040901'
    page.reload()
    assert page.locator('.blockrecord18').count()==2
    assert '01081040901' in page.locator('.blockloc18').inner_text()
    page.get_by_role('button',name='Change',exact=True).click()
    page.get_by_role('button',name='Clear saved tract').click()
    assert page.locator('.blockrecord18').count()==0
    assert not page.evaluate("localStorage.getItem('nav8tract')")
    click(page,'.block18>.memberback17')
    assert page.locator('.member17').is_visible()
    print('My Block access, five questions, official links, exact tract matching, example isolation, save/clear and Home return passed',page.viewport_size['width'])

def personal_checks19(page,url):
    page_at(page,url,'guest')
    assert page.locator('.local19').count()==0
    assert above(page,'.weeklybenefit19')
    assert page.locator('.impact19:visible').count()==1
    page_at(page,url,'member')
    assert above(page,'.localdecision19')
    assert 'Tuscaloosa, AL · Dec 15, 2026' in page.locator('.localdecision19').inner_text()
    assert page.locator('.localdecision19').count()==1
    click(page,'.localdecision19')
    assert 'Rural King' in page.locator('.vdialog[open] h2').inner_text()
    assert page.locator('.vdialog[open] a',has_text='Source record').count()==1
    click(page,'.vdialog[open] .vclose')
    assert page.locator('.weekly19status').inner_text()=='Off'
    click(page,'.weekly17 .vweek button')
    assert page.locator('.weekly19status').inner_text()=='On'
    click(page,'.weekly17 .vweek button')
    assert page.locator('.weekly19status').inner_text()=='Off'
    page.evaluate("state.followedTopics={'Data centers':true};renderAll()")
    assert page.locator('.localdecision19').count()==0
    assert 'No matching decisions' in page.locator('.localempty19').inner_text()
    page.evaluate("state.followedTopics={'Taxes and spending':true};renderAll()")
    assert 'Tuscaloosa, AL' in page.locator('.localdecision19').inner_text()
    assert page.locator('.localhead19 h2').inner_text()=='Your followed topics'
    page.evaluate("V.tract='01081040901';renderAll()")
    assert 'Near your block' in page.locator('.localhead19 h2').inner_text()
    assert 'Auburn, AL' in page.locator('.localdecision19').inner_text()
    assert 'Earlier record' in page.locator('.localdecision19').inner_text()
    page.evaluate("V.tract='';V.scope='national';state.followedTopics={};renderAll()")
    assert 'Tuscaloosa, AL' in page.locator('.localdecision19').inner_text()
    click(page,'.memberlinks17 button')
    assert page.evaluate("V.scope==='town'")
    click(page,'.memberback17')
    page.evaluate("state.followedTowns={};V.tract='';renderAll()")
    assert page.locator('.local19').count()==0
    assert 'Choose a town' in page.locator('.member17 h1').inner_text()
    assert layout_ok(page)
    print('Relevant-only record, source detail, Weekly on/off, empty topics, exact tract, dated archive, scoped Browse and no-town state passed',page.viewport_size['width'])

def browse_checks20(page,url):
    page_at(page,url,'guest')
    click(page,'#desktop-nav button:nth-child(3),#mobile-bottom-nav button:nth-child(3)')
    assert page.locator('.townpicker20 h1').inner_text()=='Browse a town'
    assert page.locator('#account11:visible').count()==0
    assert page.locator('input:visible:not([type=range])').count()==1
    page.fill('#town-query20','Auburn')
    click(page,'#town-results20 button:has-text("Auburn, AL")')
    assert 'Auburn, AL' in page.locator('.local13 h1').inner_text()
    assert page.locator('.vstory:visible').count()>0
    assert page.locator('#account11:visible').count()==0
    assert layout_ok(page)
    click(page,'.local13 .follow13')
    assert page.locator('#account11').is_visible()
    click(page,'[aria-label="Close sign in dialog"]')
    click(page,'.change20')
    page.fill('#town-query20','Birmingham')
    assert page.locator('#town-results20 button:has-text("Birmingham, AL")').count()>0
    click(page,'#town-results20 button:has-text("Birmingham, AL")')
    assert 'Birmingham, AL' in page.locator('.local13 h1').inner_text()
    assert layout_ok(page)
    page_at(page,url,'member')
    assert page.locator('.personalstory20 .localdecision19 img').evaluate('e=>e.naturalWidth>0')
    assert page.locator('.personalstory20 .vactions button').count()==(3 if page.locator('.watch21').count() else 4)
    if page.locator('.watch21').count():
        click(page,'.watch21');assert page.locator('#sourcePlayer[open]').count()==1;click(page,'#sourcePlayer button')
    assert page.locator('.member20 .vmix>div button').count()==4
    click(page,'.member20 .vmix>div button')
    assert page.locator('#sourcePlayer[open]').count()==1
    click(page,'#sourcePlayer button')
    assert page.locator('#reel8').count()==1
    print('Public town finder, guest browsing and registration-to-follow, photo-led record and working Reels shelf passed',page.viewport_size['width'])

def mission_checks20(page,url):
    for who in ['guest','member']:
        page_at(page,url,who)
        assert page.locator('#app-header [onclick*="openAlertsModal"]').count()==0
        assert page.locator('a[href*="zeffy.com"]:visible,a[href*="every.org"]:visible').count()==0
        click(page,'.purpose a')
        assert page.locator('#mission-donate-card').is_visible()
        assert page.locator('#mission-donate-card a[href*="zeffy.com"]').count()==1
        assert page.locator('#mission-donate-card a[href*="every.org"]').count()==1
        assert page.locator('a[href*="zeffy.com"]:visible,a[href*="every.org"]:visible').count()==2
        assert layout_ok(page)
    print('Header utilities removed; donations exclusively at Mission bottom',page.viewport_size['width'])

def recovery_checks21(page,url):
    page_at(page,url,'guest')
    assert page.locator('.topiccards21 button').count()==3
    assert page.locator('.topiccards21 img').evaluate_all('a=>a.every(i=>i.naturalWidth>0)')
    assert page.locator('.discover21 button').count()==2
    assert page.locator('.discover21 img').evaluate_all('a=>a.every(i=>i.naturalWidth>0)')
    for i in range(3):
        page_at(page,url,'guest');page.locator('.topiccards21 button').nth(i).click()
        assert page.locator('.voices16 article').count()==3
        assert page.locator('.listen16:visible').count()==3
    page_at(page,url,'guest');click(page,'.discover21 button:first-child');assert page.locator('#reel8').is_visible()
    page_at(page,url,'guest');click(page,'.discover21 button:last-child');assert page.locator('.vnarrow h1').is_visible()
    page_at(page,url,'member')
    assert page.locator('.coverage21').is_visible()
    assert page.locator('.moreLocal21 .localextra21').count()>0
    assert all('Tuscaloosa, AL' in row for row in page.locator('.localextra21').all_text_contents())
    assert 'Watch from' in page.locator('.watch21').inner_text()
    assert page.locator('.weekly17').is_visible()
    # Explicit National browsing; returning Home must not replace the personalized record.
    click(page,'.coverage21 button:last-child')
    assert page.locator('.vfilters [aria-pressed=true]').inner_text()=='National'
    click(page,'.memberback17')
    assert 'Tuscaloosa, AL' in page.locator('.localdecision19').inner_text()
    # Exactly matched topic or tract only; no fallback unrelated stories in the continuation.
    page.evaluate("state.followedTopics={'Data centers':true};renderAll()")
    assert page.locator('.localextra21').count()==0
    page.evaluate("state.followedTopics={};V.tract='01081040901';renderAll()")
    assert all('Auburn, AL' in row for row in page.locator('.localextra21').all_text_contents())
    print('Visual topic cards, Reels/Maps, scope rail, local feed continuation and strict relevance passed',page.viewport_size['width'])

def setup_close21(page,url):
    page_at(page,url,'member')
    baseline=page.evaluate("JSON.stringify([state.followedTowns,state.followedTopics,state.weeklySubscribedTowns])")
    page.evaluate('editFollows(true)')
    d=page.locator('#followSetup')
    assert d.is_visible() and d.locator('#pickedTopics button').count()>=20
    close=d.locator('#closeFollow21')
    skip=d.locator('#cancelFollows')
    def inside(el):
        b=el.bounding_box();return b and b['y']>=0 and b['y']+b['height']<=page.viewport_size['height']
    assert inside(close) and inside(skip) and inside(d.locator('#applyFollows'))
    d.locator('#weekly11').check()
    d.locator('#pickedTopics button').first.click()
    d.locator('.followBody21').evaluate('e=>e.scrollTop=e.scrollHeight')
    assert inside(close) and inside(skip) and inside(d.locator('#applyFollows'))
    close.click()
    assert not d.count()
    assert page.evaluate("JSON.stringify([state.followedTowns,state.followedTopics,state.weeklySubscribedTowns])")==baseline
    page.evaluate('editFollows(true)')
    d.locator('#cancelFollows').click();assert not d.count()
    page.evaluate('editFollows()')
    page.keyboard.press('Escape');assert not d.count()
    assert page.evaluate("JSON.stringify([state.followedTowns,state.followedTopics,state.weeklySubscribedTowns])")==baseline
    print('Close, Skip, Save buttons permanently visible; X/Skip/Escape discard uncommitted registration choices',page.viewport_size['width'])

def run(page,url,baseline,simulate=False):
    baseurl=urljoin(url,baseline)
    for name,audit in [('guest',guest_checks),('member',member_checks)]:
        old=audit(page,baseurl)
        new=audit(page,url,simulate)
        # New rubric measures the explicit V17 simplification; never overwrite an old score.
        print(name,page.viewport_size['width'],'baseline',sum(old.values()),'/10; candidate',sum(new.values()),'/10. Missing:',[k for k,v in new.items() if not v])
        if not all(new.values()) or any(old[k] and not new[k] for k in old):
            raise RuntimeError('Hold release: '+name+' '+str([k for k,v in new.items() if not v]))
    guest_flows(page,url)
    block_checks(page,url)
    personal_checks19(page,url)
    browse_checks20(page,url)
    mission_checks20(page,url)
    recovery_checks21(page,url)
    setup_close21(page,url)
    print('Guest search, registration and Weekly passed',page.viewport_size['width'])

def stage(version,directory,review,current):
    if not review: raise RuntimeError("HOLD RELEASE: approved review required")
    subprocess.run([sys.executable,"release-gate.py",f"v{version}.html",review,"--version",str(version),"--current",str(current)],check=True)
    assert Path('index.html').read_bytes()==Path(f'v{version}.html').read_bytes()
    files=['index.html','versions.html',f'v{version}.html',f'comparison{version}.html','home-regression.py','home-review.json','RELEASE-CHECK.md','AGENTS.md','release-gate.py','release-review-template.json',review]
    files.extend(f'new{version}-{state}-{width}.png' for state in ['guest','member','block','blockexample'] for width in [390,1440])
    assert all(Path(f).is_file() for f in files)
    Path(directory).mkdir()
    for f in files:shutil.copy2(f,directory)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('url')
    parser.add_argument('baseline')
    parser.add_argument('--self-test',action='store_true')
    parser.add_argument('--stage',nargs=2,metavar=('VERSION','NEW_DIRECTORY'))
    parser.add_argument('--approved-review')
    parser.add_argument('--current-version',type=int,default=19)
    args=parser.parse_args()
    with sync_playwright() as pw:
        browser=pw.chromium.launch()
        for w,h in [(390,844),(1440,900)]:
            page=browser.new_page(viewport={'width':w,'height':h})
            run(page,args.url,args.baseline,args.self_test)
            page.close()
        browser.close()
    if args.stage:stage(*args.stage,args.approved_review,args.current_version)
