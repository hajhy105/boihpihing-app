import asyncio
from playwright.async_api import async_playwright
H="document.querySelectorAll('.modal,.sheet').forEach(e=>e.hidden=true)"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
        errs=[]; pg.on('pageerror', lambda e: errs.append('PAGE '+str(e)))
        await pg.goto('file:///home/claude/s2/s2.html'); await pg.wait_for_timeout(2500)
        print(await pg.evaluate("[lawCheck({id:'nr',c:30},25),lawCheck({id:'gs',c:36},24),lawCheck({id:'gs',c:36},30),lawCheck({id:'mt',c:40},50),closedNow('busan'),closedNow('gangneung')]"))
        await pg.evaluate(H); await pg.evaluate("document.getElementById('mPlay').click()"); await pg.wait_for_timeout(600)
        await pg.evaluate(H+";openSpots();document.querySelector('[data-region=gangneung]').click()"); await pg.wait_for_timeout(500)
        await pg.screenshot(path='law1.png')
        print('\n'.join(errs[:5]) or 'no errors')
        await b.close()
asyncio.run(main())
