import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
        pg = await b.new_page(viewport={'width': 390, 'height': 844})
        errs=[]; pg.on('pageerror', lambda e: errs.append('PAGE '+str(e)))
        await pg.add_init_script("""(()=>{const O=window.AudioContext;window.__notes=0;const ot=O.prototype.createOscillator;O.prototype.createOscillator=function(){window.__notes++;return ot.call(this)}})()""")
        await pg.goto('file:///home/claude/s2/s2.html'); await pg.wait_for_timeout(3000)
        await pg.mouse.click(200,300); await pg.wait_for_timeout(3000)
        n1=await pg.evaluate("window.__notes")
        await pg.evaluate("document.querySelectorAll('.modal,.sheet').forEach(e=>e.hidden=true);document.getElementById('mPlay').click()"); await pg.wait_for_timeout(500)
        await pg.evaluate("document.querySelectorAll('.modal').forEach(e=>e.hidden=true);document.querySelector('[data-region=busan]').click();document.querySelector('[data-gopoint=bs_jd]').click()"); await pg.wait_for_timeout(6000)
        n2=await pg.evaluate("window.__notes")
        print('notes', n1, n2)
        print('\n'.join(errs[:5]) or 'no errors')
        await b.close()
asyncio.run(main())
