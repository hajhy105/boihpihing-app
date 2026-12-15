import asyncio
from playwright.async_api import async_playwright
H="document.querySelectorAll('.modal,.sheet').forEach(e=>e.hidden=true)"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
        errs=[]; pg.on('pageerror', lambda e: errs.append('PAGE '+str(e)))
        await pg.goto('file:///home/claude/s2/s2.html'); await pg.wait_for_timeout(2500)
        await pg.evaluate("(()=>{const k='boih.s2';const s=JSON.parse(localStorage.getItem(k));s.pts=60000;s.coins=5000;localStorage.setItem(k,JSON.stringify(s))})()")
        await pg.reload(); await pg.wait_for_timeout(3000); await pg.evaluate(H)
        await pg.evaluate("openInv()"); await pg.wait_for_timeout(600)
        await pg.screenshot(path='r_inv1.png')
        await pg.evaluate("document.querySelector('#invScreen').scrollTop=700"); await pg.wait_for_timeout(300)
        await pg.screenshot(path='r_inv2.png')
        print('\n'.join(errs[:5]) or 'no errors')
        await b.close()
asyncio.run(main())
