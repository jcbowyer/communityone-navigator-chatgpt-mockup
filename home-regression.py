"""Validate the previous version and candidate on two widths. Install Playwright and Chromium first."""
import argparse
import json
import shutil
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
          'topic links':page.locator('.topics17 button:visible').all_text_contents()==TOPICS,
          'layout':layout_ok(page),
        }
    result=landing()
    if simulate:
        for css,field in [('.vhero','banner'),('.vvoices','discussion'),('.topics17 button','topic links')]:
            el=page.locator(css).first
            old=el.evaluate("""e=>{const old=e.outerHTML;if(e.matches('button'))e.textContent='Unrelated headline';else e.style.display='none';return old}""")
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
            'discussion':above(page,'.member17 .vvoices'),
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
    print('Guest search, registration and Weekly passed',page.viewport_size['width'])

def stage(version,directory):
    assert Path('index.html').read_bytes()==Path(f'v{version}.html').read_bytes()
    files=['index.html','versions.html',f'v{version}.html',f'comparison{version}.html','home-regression.py','home-review.json','RELEASE-CHECK.md']
    files.extend(f'new{version}-{state}-{width}.png' for state in ['guest','member'] for width in [390,1440])
    assert all(Path(f).is_file() for f in files)
    Path(directory).mkdir()
    for f in files:shutil.copy2(f,directory)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('url')
    parser.add_argument('baseline')
    parser.add_argument('--self-test',action='store_true')
    parser.add_argument('--stage',nargs=2,metavar=('VERSION','NEW_DIRECTORY'))
    args=parser.parse_args()
    with sync_playwright() as pw:
        browser=pw.chromium.launch()
        for w,h in [(390,844),(1440,900)]:
            page=browser.new_page(viewport={'width':w,'height':h})
            run(page,args.url,args.baseline,args.self_test)
            page.close()
        browser.close()
    if args.stage:stage(*args.stage)
