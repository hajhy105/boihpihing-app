import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=1)
        await pg.goto('file:///home/claude/s2/s2_dbg.html'); await pg.wait_for_timeout(2500)
        await pg.evaluate("document.querySelectorAll('.modal,.sheet').forEach(e=>e.hidden=true);document.getElementById('mPlay').click()"); await pg.wait_for_timeout(1500)
        print(await pg.evaluate("[typeof proj, proj(1.2,1.2,2.2), proj(0,2.4,5), proj(0,0,6), proj(1.2,0,.9)]"))
        await b.close()
asyncio.run(main())
