from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=b.new_page(viewport={'width':360,'height':740})
  errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto('file:///tmp/dbg_j.html');pg.wait_for_timeout(2500)
  print(errs)
  for n in ['네이비 낚시복','옐로 편광 선글라스','밀짚모자','구명조끼','부산','제주','서울','갯지렁이','크릴']:print(pg.evaluate(f"__j('{n}')"))
  print(errs)
