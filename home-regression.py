"""Run with Playwright for Python against a local server, e.g. python home-regression.py http://localhost:8000/index.html"""
from playwright.sync_api import sync_playwright
import sys

def check(page, url):
    def click(selector):
        page.locator(selector).filter(visible=True).first.click()
    def home():
        assert page.locator('.vhero h1').inner_text()=='What is your local government deciding?'
        assert page.locator('.vhero input:visible').count()==1
        assert page.locator('#app-header input:visible').count()==0
        assert page.locator('.vhero .vweek button').is_visible()
        assert 'What are people talking about?' in page.locator('.vvoices').inner_text()
        assert page.locator('.vquotes button:visible').count()==3
        assert page.locator('.local13,.vstory').count()==0
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.goto(url+'?as=guest')
    home()
    click('.vquotes button')
    assert page.locator('#sourcePlayer[open] iframe').is_visible()
    click('#sourcePlayer button')
    click('.vvoices')
    click('.vnarrow button')
    home()
    page.fill('.vhero input','Auburn')
    click('.vhero form button')
    assert page.locator('.tools13').first.is_visible()
    click('.tools13 .follow13')
    assert page.locator('#account11').is_visible()
    click('[aria-label="Close sign in dialog"]')
    click('.vnarrow button')
    home()
    click('.vhero .vweek button')
    assert page.locator('#weeklyEmail13').is_visible()
    click('.vclose')
    page.goto(url+'?as=member')
    assert page.locator('.vhero,.vquotes').count()==0
    assert page.locator('.vstory').first.is_visible()
    assert page.locator('#app-header input:visible').count()==1
    click('#mobile-auth-slot>button,#desktop-auth-slot>button')
    click('[onclick="signOutUser()"]')
    home()

from urllib.parse import urljoin, urlparse, parse_qs
from pathlib import Path
import json, shutil
review=json.loads(Path(__file__).with_name('home-review.json').read_text())

def audit(page,url,simulate=False):
    page.goto(url+'?as=guest')
    page.wait_for_selector('.vhero, .vstory')
    def above(css):
        el=page.locator(css).first
        box=el.bounding_box() if el.is_visible() else None
        return bool(box and box['y']>=0 and box['y']+box['height']<=page.viewport_size['height']-55)
    def landing():
        cards=page.locator('.vquotes button:visible')
        return {
          'banner':above('.vhero h1') and page.locator('.vhero h1').inner_text()=='What is your local government deciding?' and page.locator('.vhero img:visible').evaluate_all('a=>a.some(i=>i.naturalWidth>0)'),
          'mission':'A nonprofit, nonpartisan navigator for your local government.' in page.locator('body').inner_text() and page.get_by_text('Our mission',exact=False).first.is_visible(),
          'search':above('.vhero input') and page.locator('input:visible:not([type=range])').count()==1,
          'weekly':above('.vhero .vweek button'),
          'discussion':above('.vvoices') and 'What are people talking about?' in page.locator('.vvoices').inner_text() and page.locator('.vvoices').get_attribute('href')=='#voices',
          'guest layout':page.locator('.local13,.vstory').count()==0 and page.evaluate('document.documentElement.scrollWidth<=innerWidth'),
          'dated cards':cards.count()==3 and cards.evaluate_all("""a=>a.every(b=>b.querySelector('img')?.naturalWidth>0 && /202[0-9]/.test(b.querySelector('.qmeta9')?.innerText))"""),
          'reviewed topics':cards.evaluate_all("""a=>a.map(b=>[b.querySelector('small')?.textContent,b.querySelector('q')?.textContent,b.querySelector('.qmeta9')?.textContent])""")==[r[:3] for r in review]
        }
    result=landing()
    if simulate:
        for css,field in [('.vhero','banner'),('.vvoices','discussion'),('.vquotes q','reviewed topics')]:
            el=page.locator(css).first
            old=el.evaluate("""e=>{const old=e.outerHTML;if(e.matches('q'))e.textContent='How do you know?';else e.style.display='none';return old}""")
            damaged=landing()
            assert not damaged[field] and (field!='reviewed topics' or damaged['dated cards']),field
            el.evaluate('(e,s)=>e.outerHTML=s',old)
            print('Rejected simulated regression:', field)
    matches=[]
    for i,(_,_,_,video,second) in enumerate(review):
        btn=page.locator('.vquotes button').nth(i)
        if not btn.is_visible():break
        btn.click()
        src=urlparse(page.locator('#sourcePlayer[open] iframe').get_attribute('src'))
        matches.append(src.path=='/embed/'+video and parse_qs(src.query).get('start')==[str(second)])
        page.locator('#sourcePlayer button').first.click()
    result['recordings']=len(matches)==3 and all(matches)
    result['decision context']=False
    if page.locator('.vvoices').is_visible():
        page.locator('.vvoices').click()
        result['decision context']=page.locator('.voices16 article .record16:visible').count()==3 and page.locator('.listen16 q').all_text_contents()==[r[1] for r in review]
    print(url,page.viewport_size['width'],sum(result.values()),'/10. Missing:',[k for k,v in result.items() if not v])
    return result

def run(page,url,base,simulate):
    previous=audit(page,urljoin(url,base))
    candidate=audit(page,url,simulate)
    lost=[k for k in previous if previous[k] and not candidate[k]]
    if lost or not all(candidate.values()):
        raise RuntimeError('Hold release. Lost checks: '+str(lost)+'; failed: '+str([k for k,v in candidate.items() if not v]))
    check(page,url)
    print('Guest and member flows passed',page.viewport_size['width'])

def stage(version,directory):
    assert Path('index.html').read_bytes()==Path(f'v{version}.html').read_bytes()
    files=['index.html','versions.html',f'v{version}.html',f'comparison{version}.html','home-regression.py','home-review.json','RELEASE-CHECK.md']
    files.extend(f'new{version}-{state}-{width}.png' for state in ['guest','member'] for width in [390,1440])
    assert all(Path(f).is_file() for f in files)
    Path(directory).mkdir()
    for f in files:shutil.copy2(f,directory)

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('url')
    parser.add_argument('baseline',help='previous published HTML, e.g. v15.html')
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
