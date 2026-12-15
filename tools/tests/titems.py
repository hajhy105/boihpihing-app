import asyncio
from playwright.async_api import async_playwright
H="document.querySelectorAll('.modal,.sheet').forEach(e=>e.hidden=true)"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
        errs=[]; pg.on('pageerror', lambda e: errs.append('PAGE '+str(e)))
        await pg.goto('file:///home/claude/s2/s2.html'); await pg.wait_for_timeout(2500)
        await pg.evaluate("(()=>{const k=Object.keys(localStorage).find(k=>k.startsWith('boih.s2'));const s=JSON.parse(localStorage.getItem(k));s.coins=2000;localStorage.setItem(k,JSON.stringify(s))})()")
        await pg.reload(); await pg.wait_for_timeout(3000); await pg.evaluate(H)
        await pg.evaluate("document.querySelector('#s2Bar [data-go=mShop]').click()"); await pg.wait_for_timeout(500)
        await pg.evaluate("document.getElementById('s2Items').scrollIntoView()"); await pg.wait_for_timeout(200)
        await pg.screenshot(path='i1.png')
        for i,sel in [(0,"[data-s2buy=ramen]"),(1,"[data-s2buy=chair]"),(3,"[data-s2buy=g_blue]")]:
            await pg.evaluate(f"document.getElementById('s2Items').children[{i}].click()"); await pg.wait_for_timeout(300)
            await pg.evaluate(f"document.querySelector('#tdBody {sel}').click()"); await pg.wait_for_timeout(300)
        await pg.screenshot(path='i2.png')
        await pg.evaluate(H); await pg.evaluate("document.getElementById('mPlay').click()"); await pg.wait_for_timeout(500)
        await pg.evaluate(H+";document.querySelector('[data-region=busan]').click();document.querySelector('[data-gopoint=bs_mr]').click()"); await pg.wait_for_timeout(4500)
        await pg.evaluate(H); await pg.evaluate("document.getElementById('ramenBtn').click()"); await pg.wait_for_timeout(800)
        await pg.screenshot(path='i3.png')
        await pg.evaluate(H+";document.getElementById('toMenu').click()"); await pg.wait_for_timeout(600)
        await pg.evaluate(H+";document.getElementById('mtNick').click()"); await pg.wait_for_timeout(400)
        await pg.screenshot(path='i4.png')
        print('\n'.join(errs[:5]) or 'no errors')
        await b.close()
asyncio.run(main())
