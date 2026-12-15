import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
        await pg.goto('file:///home/claude/s2/s2.html'); await pg.wait_for_timeout(2500)
        print(await pg.evaluate("[typeof drawChair, typeof drawAnglerBody, (drawAnglerBody+'').includes('SIT'), Object.keys(localStorage)]"))
        print(await pg.evaluate("(()=>{const k=Object.keys(localStorage).find(k=>k.startsWith('boih.s2'));return k+' '+localStorage.getItem(k).slice(0,80)})()"))
        await b.close()
asyncio.run(main())
