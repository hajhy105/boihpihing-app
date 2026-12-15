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
        await pg.goto('file:///home/claude/s2/s2_dbg.html'); await pg.wait_for_timeout(3500)
        await pg.evaluate(H); await pg.wait_for_timeout(2500)
        await pg.screenshot(path=O+'s1_title.png')
        await pg.evaluate("document.getElementById('mPlay').click()"); await pg.wait_for_timeout(600)
        await pg.evaluate(H+";openSpots();document.querySelector('[data-region=busan]').click()"); await pg.wait_for_timeout(800)
        await pg.screenshot(path=O+'s3_rooms.png')
        await pg.evaluate("document.querySelector('[data-gopoint^=bs]').click()"); await pg.wait_for_timeout(5000)
        await pg.evaluate(H+';__clear()'); await pg.wait_for_timeout(1500)
        await pg.screenshot(path=O+'s2_busan.png')
        # catch
        bb=await pg.evaluate("(()=>{const b=[...document.querySelectorAll('button')].find(x=>x.offsetParent&&/던지기/.test(x.textContent));const r=b.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]})()")
        for rnd_ in range(20):
            await pg.mouse.click(bb[0],bb[1]); await pg.wait_for_timeout(600); await pg.mouse.click(bb[0],bb[1])
            for i in range(200):
                if await pg.evaluate("__st()")=='bite': break
                await pg.wait_for_timeout(100)
            await pg.mouse.click(bb[0],bb[1]); await pg.wait_for_timeout(100)
            await pg.mouse.move(bb[0],bb[1]); await pg.mouse.down()
            shot=False
            for i in range(300):
                s=await pg.evaluate("__st()")
                if s=='fight' and not shot and i>12:
                    await pg.screenshot(path=O+'s4_fight.png'); shot=True
                if s=='result': break
                await pg.wait_for_timeout(80)
            await pg.mouse.up(); await pg.wait_for_timeout(1500)
            txt=await pg.evaluate("document.getElementById('res').innerText")
            if '놓친' not in txt and '꽝' not in txt and '청소' not in txt and '건진' not in txt and '발견' not in txt and '놓아줬' not in txt and len(txt)>10 and 'kg' in txt:
                await pg.wait_for_timeout(1200); await pg.screenshot(path=O+'s5_catch.png'); print('catch',txt[:30].replace('\n',' ')); break
            await pg.wait_for_timeout(1500); await pg.mouse.click(180,200); await pg.wait_for_timeout(600)
        await pg.mouse.click(180,200); await pg.wait_for_timeout(800)
        # board
        await pg.evaluate(H+";save=null"); 
        await pg.evaluate("document.querySelector('#s2Bar [data-go=board]')&&0")
        print('\n'.join(errs[:5]) or 'no errors')
        await b.close()
asyncio.run(main())
