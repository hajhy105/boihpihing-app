import asyncio
from playwright.async_api import async_playwright
H="document.querySelectorAll('.modal,.sheet').forEach(e=>e.hidden=true)"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
        errs=[]; pg.on('pageerror', lambda e: errs.append('PAGE '+str(e)))
        await pg.goto('file:///home/claude/s2/s2.html'); await pg.wait_for_timeout(2500)
        await pg.evaluate(H); await pg.evaluate("document.getElementById('mPlay').click()"); await pg.wait_for_timeout(500)
        await pg.evaluate(H+";try{document.querySelector('[data-region=gangneung]').click();document.querySelector('[data-gopoint=gn_jm]').click()}catch(e){}"); await pg.wait_for_timeout(4500)
        await pg.evaluate(H); await pg.screenshot(path='a0.png')
        btn=await pg.query_selector('#castBtn') or await pg.query_selector('.castbtn')
        await pg.evaluate("document.querySelectorAll('.modal,.sheet').forEach(e=>e.hidden=true)")
        # 던지기 버튼 누르고 있기 (조준)
        bb=await pg.evaluate("(()=>{const b=[...document.querySelectorAll('button')].find(x=>x.offsetParent&&/던지기/.test(x.textContent));const r=b.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]})()")
        await pg.mouse.click(bb[0],bb[1]); await pg.wait_for_timeout(700)
        await pg.screenshot(path='a1.png')
        await pg.mouse.click(bb[0],bb[1]); await pg.wait_for_timeout(9000)
        await pg.mouse.click(bb[0],bb[1]); await pg.wait_for_timeout(300)
        await pg.mouse.move(bb[0],bb[1]); await pg.mouse.down(); await pg.wait_for_timeout(900)
        await pg.screenshot(path='a2.png'); await pg.mouse.up()
        print('\n'.join(errs[:5]) or 'no errors')
        await b.close()
asyncio.run(main())
