from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=b.new_page(viewport={'width':360,'height':740},has_touch=True)
  errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto('file:///home/claude/s2/preview_card.html');pg.wait_for_timeout(2500);pg.evaluate("document.querySelectorAll('.modal').forEach(m=>{m.style.display='none'})")
  pg.locator('#mPlay').click();pg.wait_for_timeout(1200);pg.add_style_tag(content='.toast,#toast{display:none!important}');pg.wait_for_timeout(200);pg.screenshot(path='/tmp/h1.png')
  pg.locator('#hotBar .hotC.sea .hotGo').click();pg.wait_for_timeout(1500);pg.screenshot(path='/tmp/h2.png');print(errs)
