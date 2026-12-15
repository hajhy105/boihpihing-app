import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
        errs=[]; pg.on('pageerror', lambda e: errs.append('PAGE '+str(e)))
        await pg.goto('file:///home/claude/s2/s2.html'); await pg.wait_for_timeout(5000)
        await pg.evaluate("document.querySelectorAll('.modal,.sheet').forEach(e=>e.hidden=true)")
        await pg.wait_for_timeout(1500);await pg.evaluate("document.getElementById('evClose').click();document.querySelectorAll('.modal,.sheet').forEach(e=>e.hidden=true)");await pg.wait_for_timeout(1700)
        await pg.screenshot(path='q1.png')
        await pg.click('#s2Menu'); await pg.wait_for_timeout(400)
        await pg.screenshot(path='q2.png')
        await pg.click('#mTree [data-go=mQuest]'); await pg.wait_for_timeout(400)
        print('quest:', await pg.evaluate("!document.getElementById('questModal').hidden"), 'tree hidden', await pg.evaluate("document.getElementById('mTree').hidden"))
        await pg.evaluate("document.querySelectorAll('.modal,.sheet').forEach(e=>e.hidden=true)")
        await pg.click('#s2Set'); await pg.wait_for_timeout(300)
        print('set:', await pg.evaluate("!document.getElementById('setModal').hidden"))
        await pg.evaluate("document.querySelectorAll('.modal,.sheet').forEach(e=>e.hidden=true)")
        await pg.click('#s2Bar [data-go=mShop]'); await pg.wait_for_timeout(300)
        print('shop:', await pg.evaluate("!document.getElementById('shopScreen').hidden"))
        print('\n'.join(errs[:5]) or 'no errors')
        await b.close()
asyncio.run(main())
