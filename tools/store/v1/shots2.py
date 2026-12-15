import asyncio
from playwright.async_api import async_playwright
H="document.querySelectorAll('.modal,.sheet').forEach(e=>e.hidden=true)"
O='/home/claude/store2/'
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 360, 'height': 640}, device_scale_factor=3)
        await pg.add_init_script("(()=>{const D=Date,off=Date.UTC(2026,11,12,5,10)-D.now();class FD extends D{constructor(...a){if(a.length)super(...a);else super(D.now()+off)}static now(){return D.now()+off}};window.Date=FD})()")
        errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('file:///home/claude/s2/s2_dbg.html'); await pg.wait_for_timeout(3000)
        await pg.evaluate(H); await pg.evaluate("document.getElementById('mPlay').click()"); await pg.wait_for_timeout(600)
        await pg.evaluate(H+";openSpots();document.querySelector('[data-region=busan]').click();document.querySelector('[data-gopoint^=bs]').click()"); await pg.wait_for_timeout(5000)
        await pg.evaluate(H+';__clear()'); await pg.wait_for_timeout(5000)
        await pg.screenshot(path=O+'s2_busan.png')
        await pg.evaluate(H+";openSpots();document.querySelector('[data-region=jeju]').click();document.querySelector('[data-gopoint^=jj]').click()"); await pg.wait_for_timeout(1500)
        await pg.screenshot(path=O+'s6_plane.png')
        await pg.wait_for_timeout(4500); await pg.evaluate(H+';__clear()'); await pg.wait_for_timeout(5000)
        await pg.screenshot(path=O+'s7_jeju.png')
        await pg.evaluate(H+";openSpots();document.querySelector('[data-region=incheon]').click();document.querySelector('[data-gopoint^=ic]').click()"); await pg.wait_for_timeout(1600)
        await pg.screenshot(path=O+'s8_train.png')
        await pg.wait_for_timeout(4000); await pg.evaluate(H)
        await pg.evaluate("document.querySelector('#s2Bar [data-go=board]')")
        await pg.evaluate("openBoard&&0")
        await pg.evaluate("(()=>{const b=document.querySelector('[data-go=board]');b&&b.click()})()"); await pg.wait_for_timeout(500)
        await pg.evaluate("document.getElementById('brAgree')&&!document.getElementById('brdRule').hidden&&document.getElementById('brAgree').click()"); await pg.wait_for_timeout(1200)
        await pg.screenshot(path=O+'s9_board.png')
        print('\n'.join(errs[:5]) or 'no errors')
        await b.close()
asyncio.run(main())
