from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=b.new_page(viewport={'width':820,'height':400})
  errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto('file:///tmp/dbg_iw.html');pg.wait_for_timeout(2500)
  pg.evaluate("""__ft([['basic',{},0],['basic',{suit:'su_navy'},0],['night',{suit:'su_navy',shoes:'sh_boot'},0],['captain',{suit:'su_white',glove:'gl_neo',polar:'pl_yellow'},0],['basic',{suit:'su_red',lamp:'lp_led',shoes:'sh_spike'},1]])""")
  pg.wait_for_timeout(300);pg.screenshot(path='/tmp/f3.png');print(errs)
