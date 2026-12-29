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
        assert 'What people say at meetings' in page.locator('.vvoices').inner_text()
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

if __name__=='__main__':
    with sync_playwright() as pw:
        browser=pw.chromium.launch()
        for w,h in [(390,844),(1440,900)]:
            page=browser.new_page(viewport={'width':w,'height':h})
            check(page,sys.argv[1])
            page.close()
        browser.close()
