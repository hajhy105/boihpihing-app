import asyncio
from playwright.async_api import async_playwright
H="document.querySelectorAll('.modal,.sheet').forEach(e=>e.hidden=true)"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 390, 'height': 844})
        await pg.goto('file:///home/claude/s2/s2_dbg.html'); await pg.wait_for_timeout(2500)
        await pg.evaluate(H); await pg.evaluate("document.getElementById('mPlay').click()"); await pg.wait_for_timeout(500)
        await pg.evaluate(H+";openSpots();document.querySelector('[data-region=tongyeong]').click();document.querySelector('[data-gopoint^=ty]').click()")
        await pg.wait_for_timeout(6000); await pg.evaluate(H)
        await pg.screenshot(path='/home/claude/s2/ty_game.png',clip={'x':0,'y':150,'width':390,'height':260})
        await b.close()
asyncio.run(main())
