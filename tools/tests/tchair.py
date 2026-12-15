import asyncio
from playwright.async_api import async_playwright
H="document.querySelectorAll('.modal,.sheet').forEach(e=>e.hidden=true)"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
        errs=[]; pg.on('pageerror', lambda e: errs.append('PAGE '+str(e)))
        await pg.goto('file:///home/claude/s2/s2.html'); await pg.wait_for_timeout(2500)
        await pg.evaluate("(()=>{const k=Object.keys(localStorage).find(k=>k.startsWith('boih.s2'));const s=JSON.parse(localStorage.getItem(k));s.chair=true;s.chairOn=true;s.ramenFx=5;localStorage.setItem(k,JSON.stringify(s))})()")
        await pg.reload(); await pg.wait_for_timeout(3000); await pg.evaluate(H)
        await pg.evaluate("document.getElementById('mPlay').click()"); await pg.wait_for_timeout(500)
        await pg.evaluate(H+";document.querySelector('[data-region=busan]').click();document.querySelector('[data-gopoint=bs_jd]').click()"); await pg.wait_for_timeout(4500)
        await pg.evaluate(H); await pg.wait_for_timeout(500)
        await pg.screenshot(path='c1.png')
        print('\n'.join(errs[:5]) or 'no errors')
        await b.close()
asyncio.run(main())
