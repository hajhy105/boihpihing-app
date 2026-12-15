import asyncio,base64
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page()
        await pg.goto('file:///home/claude/s2/s2_dbg.html');await pg.wait_for_timeout(2500)
        for k in ['vetf','vetn']:
            d=await pg.evaluate(f"(()=>{{try{{return angSpr('{k}').toDataURL()}}catch(e){{return 'ERR '+e}}}})()")
            if d.startswith('data:'):open(k+'.png','wb').write(base64.b64decode(d.split(',')[1]));print(k,'ok')
            else:print(k,d)
        await b.close()
asyncio.run(main())
