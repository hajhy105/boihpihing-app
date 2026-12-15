import asyncio,base64
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page()
        await pg.goto('file:///home/claude/s2/s2_dbg2.html');await pg.wait_for_timeout(2500)
        print(await pg.evaluate("__FISH.filter(f=>!f.kind).map(f=>f.id+':'+f.name).join(' ')"))
        for fid in ['cd','by','gs','ny','dl','cs']:
            d=await pg.evaluate(f"(()=>{{const f=__FISH.find(x=>x.id=='{fid}');if(!f)return'';return fishSprite(f,46).toDataURL()}})()")
            if d:open(f'fish_{fid}.png','wb').write(base64.b64decode(d.split(',')[1]));print('ok',fid)
        await b.close()
asyncio.run(main())
