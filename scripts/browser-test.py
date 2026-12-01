from playwright.sync_api import sync_playwright
from pathlib import Path
from json import loads
p=Path(__file__).resolve().parents[1]; d=loads((p/'content/data.json').read_text()); print('programs',len(d['programs']),'sectors',len(d['sectors']),'values',len(d['values'])); print('categories',d['categories']);print('lab',d['lab']); errors=[]; over=[]
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=browser.new_page(viewport={'width':1440,'height':900},reduced_motion='reduce');page.on('pageerror',lambda e:errors.append(str(e)));base='';page.evaluate("Object.defineProperty(window,'localStorage',{value:{d:{},getItem(k){return this.d[k]??null},setItem(k,v){this.d[k]=v}}});Object.defineProperty(window,'sessionStorage',{value:{getItem(){return '1'}}})");page.set_content((p/'preview.html').read_text());page.wait_for_selector('h1');page.screenshot(path=str(p/'turning-point-home-ar.png'));
 for width in [360,768,1024,1440,1920]:
  page.set_viewport_size({'width':width,'height':900})
  for locale in ['ar','en']:
   for route in d['slugs']:
    page.evaluate('(hash)=>location.hash=hash', '#/'+locale+('/'+route if route else ''));page.wait_for_timeout(35)
    if page.evaluate('document.documentElement.scrollWidth > innerWidth + 1'):over.append((width,locale,route,page.evaluate('document.documentElement.scrollWidth')))
    assert page.locator('main h1').count()==1,(locale,route)
 print('overflow',over)
 page.set_viewport_size({'width':1440,'height':900});page.evaluate('(hash)=>location.hash=hash', '#/en');page.wait_for_timeout(100);page.screenshot(path=str(p/'turning-point-home-en.png'));
 page.evaluate('(hash)=>location.hash=hash', '#/ar/programs');page.wait_for_timeout(80);assert page.locator('#program-results article').count()==41;page.locator('#aud').select_option('0');assert page.locator('#program-results article').count()==12;page.locator('#search').fill('قادة');assert page.locator('#program-results article').count()==1;page.locator('#program-results [data-action=program]').first.click();assert page.locator('dialog').evaluate('(el)=>el.open');page.locator('[data-action=register]').click();form=page.locator('dialog form');form.locator('[name=name]').fill('Test user');form.locator('[name=email]').fill('test@example.com');form.locator('button[type=submit]').click();assert 'بنجاح' in form.locator('.form-status').inner_text();page.locator('[data-action=close]').click();page.locator('#search').fill('');page.locator('#aud').select_option('');page.locator('[data-view=calendar]').click();assert page.locator('.cal-day').count()>=31;page.locator('[data-action=month][data-dir="1"]').click();assert 'فبراير' in page.locator('.calendar-bar h3').inner_text();page.screenshot(path=str(p/'turning-point-calendar.png'));
 page.evaluate('(hash)=>location.hash=hash', '#/en/personal');page.wait_for_timeout(80);page.locator('[data-quiz=path]').click();
 for i in range(6):page.locator('[data-action=answer]').nth(2).click()
 assert 'My Turning Point' in page.locator('#result-path').inner_text();page.locator('#goal-options input').nth(0).check();page.locator('#goal-options input').nth(1).check();page.locator('[data-action=idp]').click();assert '90 days' in page.locator('#result-idp').inner_text();page.evaluate('(hash)=>location.hash=hash', '#/ar/personal');page.wait_for_timeout(80);assert 'نقطة تحولي' in page.locator('#result-path').inner_text();
 page.evaluate('(hash)=>location.hash=hash', '#/ar/academy');page.wait_for_timeout(80);page.locator('[data-action=level][data-id="4"]').click();assert '6–9 أشهر' in page.locator('#level-detail').inner_text();page.locator('[data-quiz=leadership]').click();
 for i in range(5):page.locator('[data-action=answer]').nth(1).click()
 assert 'قيادة فرق العمل' in page.locator('#result-leadership').inner_text();page.screenshot(path=str(p/'turning-point-academy.png'));
 page.evaluate('(hash)=>location.hash=hash', '#/en/services');page.wait_for_timeout(80);page.locator('[data-quiz=productivity]').click();
 for i in range(10):page.locator('[data-action=answer]').nth(i%5).click()
 assert page.locator('#result-productivity svg').count()==1;page.evaluate('(hash)=>location.hash=hash', '#/ar/initiatives');page.wait_for_timeout(80);page.locator('#initiative-filter').select_option('1');assert page.locator('[data-initiative]:visible').count()>0;page.locator('[data-action=faq]').click();assert page.locator('.faq-list details').count()==6;page.keyboard.press('Escape');
 page.set_viewport_size({'width':360,'height':800});page.evaluate('(hash)=>location.hash=hash', '#/ar');page.wait_for_timeout(80);page.screenshot(path=str(p/'turning-point-mobile.png'));page.locator('[data-action=nav]').click();assert page.locator('.dialog-nav a').count()==11;page.locator('.dialog-nav a').nth(3).click();page.wait_for_timeout(80);assert page.locator('#program-results article').count()==41;print('errors',errors);browser.close()
 assert not errors,errors
