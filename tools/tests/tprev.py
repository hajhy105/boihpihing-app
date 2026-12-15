import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
        pg = await b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
        errs=[]; pg.on('pageerror', lambda e: errs.append('PAGE '+str(e)))
        await pg.goto('file:///home/claude/s2/music_preview.html'); await pg.wait_for_timeout(800)
        for k in ['busan','jeju','title']:
            await pg.click(f'[data-k={k}]'); await pg.wait_for_timeout(1500)
        await pg.click('#night'); await pg.wait_for_timeout(1200)
        await pg.screenshot(path='mp.png',full_page=True)
        print('\n'.join(errs) or 'no errors')
        await b.close()
asyncio.run(main())
