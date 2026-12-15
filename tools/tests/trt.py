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
        for tag,reg,pt in [('t','incheon','ic_yb'),('p','jeju','jj_ih')]:
            await pg.evaluate(H+f";openSpots();document.querySelector('[data-region={reg}]').click();(document.querySelector('[data-gopoint^={pt[:2]}]')).click()")
            for k in range(30):
                await pg.screenshot(path=f'/home/claude/s2/rt/{tag}{k:02d}.png'); await pg.wait_for_timeout(110)
            await pg.wait_for_timeout(1500); await pg.evaluate(H)
        print('\n'.join(errs[:5]) or 'no errors')
        await b.close()
asyncio.run(main())
