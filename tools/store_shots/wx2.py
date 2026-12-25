from shots import *
build('/home/claude/s2/s2.html',False,"window.__E=s=>eval(s);")
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);S=[]
    for k in('rain','snow'):
        pg=page(b,16);go(pg,'jj_ih');E(pg,f"WX_OVERRIDE='{k}';WX=weather();0");cast(pg);E(pg,"waitT=999;0")
        for n in range(6):
            pg.wait_for_timeout(9000);shot(pg,f'w2_{k}{n}');S.append(Image.open(f'raw/w2_{k}{n}.png').convert('RGB').resize((330,539)))
        pg.close()
    W=Image.new('RGB',(336*6,1090))
    for i,x in enumerate(S):W.paste(x,(336*(i%6),545*(i//6)))
    W.save('wx2.png')
