import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
        errs=[]; pg.on('pageerror', lambda e: errs.append('PAGE '+str(e)))
        await pg.goto('file:///home/claude/s2/s2.html'); await pg.wait_for_timeout(2500)
        print(errs)
        r = await pg.evaluate("""()=>{try{document.getElementById('mPlay').click()}catch(e){return 'click '+e}
          const el=document.getElementById('spotList');return [document.getElementById('spotScreen').hidden, el.innerHTML.length, el.innerHTML.slice(0,300)]}""")
        print(r); print(errs)
        await b.close()
asyncio.run(main())
