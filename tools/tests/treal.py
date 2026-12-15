import asyncio
from playwright.async_api import async_playwright
H="document.querySelectorAll('.modal,.sheet').forEach(e=>e.hidden=true)"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
        errs=[]; pg.on('pageerror', lambda e: errs.append('PAGE '+str(e)))
        await pg.goto('file:///home/claude/s2/s2_dbg.html'); await pg.wait_for_timeout(2500)
        await pg.evaluate(H); await pg.evaluate("document.getElementById('mPlay').click()"); await pg.wait_for_timeout(500)
        await pg.evaluate(H+";try{document.querySelector('[data-region=busan]').click();document.querySelector('[data-gopoint=bs_mr]').click()}catch(e){}"); await pg.wait_for_timeout(4500)
        await pg.evaluate(H)
        bb=await pg.evaluate("(()=>{const b=[...document.querySelectorAll('button')].find(x=>x.offsetParent&&/던지기/.test(x.textContent));const r=b.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]})()")
        done=False
        for round_ in range(3):
            await pg.mouse.click(bb[0],bb[1]); await pg.wait_for_timeout(600); await pg.mouse.click(bb[0],bb[1])
            for i in range(200):
                if await pg.evaluate("__st()")=='bite': break
                await pg.wait_for_timeout(100)
            await pg.mouse.click(bb[0],bb[1]); await pg.wait_for_timeout(100)
            await pg.mouse.move(bb[0],bb[1]); await pg.mouse.down()
            for i in range(300):
                s=await pg.evaluate("__st()")
                if s=='result': break
                await pg.wait_for_timeout(100)
            await pg.mouse.up(); await pg.wait_for_timeout(600)
            txt=await pg.evaluate("(document.querySelector('#result')||document.body).innerText.slice(0,200)")
            await pg.screenshot(path=f'res{round_}.png')
            print(round_, txt.replace('\n',' | ')[:160])
            await pg.evaluate(H)
            await pg.mouse.click(200,400); await pg.wait_for_timeout(800)
        await pg.evaluate("openDex&&openDex()"); await pg.wait_for_timeout(500); await pg.screenshot(path='dex.png')
        print('\n'.join(errs[:5]) or 'no errors')
        await b.close()
asyncio.run(main())
