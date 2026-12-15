import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
        errs=[]; pg.on('pageerror', lambda e: errs.append('PAGE '+str(e)))
        await pg.goto('file:///home/claude/s2/s2.html'); await pg.wait_for_timeout(4500)
        await pg.evaluate("document.querySelectorAll('.modal,.sheet').forEach(e=>e.hidden=true)")
        await pg.evaluate("document.getElementById('mPlay').click()"); await pg.wait_for_timeout(800)
        await pg.evaluate("document.querySelectorAll('.modal').forEach(e=>e.hidden=true)")
        await pg.screenshot(path='r1.png')
        await pg.evaluate("document.querySelector('[data-region=jeju]').click()"); await pg.wait_for_timeout(500)
        await pg.screenshot(path='r2.png')
        await pg.evaluate("document.querySelector('[data-gopoint=jj_ms]').click()"); await pg.wait_for_timeout(5000)
        await pg.evaluate("document.querySelectorAll('.modal').forEach(e=>e.hidden=true)")
        await pg.screenshot(path='r3.png')
        print(await pg.evaluate("document.getElementById('spotChip').textContent"), await pg.evaluate("document.getElementById('coins').textContent"))
        print('\n'.join(errs[:5]) or 'no errors')
        await b.close()
asyncio.run(main())
