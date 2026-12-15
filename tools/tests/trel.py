import asyncio
from playwright.async_api import async_playwright
H="document.querySelectorAll('.modal,.sheet').forEach(e=>e.hidden=true)"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=1)
        errs=[]; pg.on('pageerror', lambda e: errs.append('PAGE '+str(e)))
        await pg.goto('file:///home/claude/s2/s2_dbg.html'); await pg.wait_for_timeout(2500)
        await pg.evaluate(H); await pg.evaluate("document.getElementById('mPlay').click()"); await pg.wait_for_timeout(500)
        await pg.evaluate(H+";try{openSpots();document.querySelector('[data-region=busan]').click();document.querySelector('[data-gopoint=bs_mr]').click()}catch(e){}"); await pg.wait_for_timeout(4500)
        await pg.evaluate(H)
        bb=await pg.evaluate("(()=>{const b=[...document.querySelectorAll('button')].find(x=>x.offsetParent&&/던지기/.test(x.textContent));const r=b.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]})()")
        for rnd_ in range(10):
            await pg.mouse.click(bb[0],bb[1]); await pg.wait_for_timeout(600); await pg.mouse.click(bb[0],bb[1])
            for i in range(200):
                if await pg.evaluate("__st()")=='bite': break
                await pg.wait_for_timeout(100)
            await pg.mouse.click(bb[0],bb[1]); await pg.wait_for_timeout(100)
            await pg.mouse.move(bb[0],bb[1]); await pg.mouse.down()
            for i in range(300):
                if await pg.evaluate("__st()")=='result': break
                await pg.wait_for_timeout(80)
            await pg.mouse.up()
            txt=await pg.evaluate("document.getElementById('res').innerText.slice(0,40)")
            if '놓아줬' in txt:
                for k in range(80):
                    await pg.screenshot(path=f'/home/claude/s2/rel3/r{k:02d}.png'); await pg.wait_for_timeout(60)
                print('captured', txt.replace('\n',' '))
                break
            print('round',rnd_,txt.replace('\n',' '))
            await pg.wait_for_timeout(2600); await pg.mouse.click(200,300); await pg.wait_for_timeout(700)
        print('\n'.join(errs[:5]) or 'no errors')
        await b.close()
asyncio.run(main())
