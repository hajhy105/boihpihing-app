from h import *
import base64,io
def b64(im):
    b=io.BytesIO();im.save(b,'PNG');return base64.b64encode(b.getvalue()).decode()
r=Image.open('raw/w2_rain1.png').convert('RGB');s=Image.open('raw/w2_snow1.png').convert('RGB')
u=Image.open('/mnt/user-data/uploads/84a17765-image.jpg').convert('RGB').crop((62,1500,1128,2112))
FC=open(F+'fonts.css').read().replace('url(','url(https://fonts.gstatic.com/x/')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);q=b.new_page(viewport={'width':1080,'height':1920});route(q)
    q.set_content(f"""<style>{FC}*{{box-sizing:border-box}}body{{margin:0;width:1080px;height:1920px;background:#3a5a78;overflow:hidden;text-align:center;color:#fff;font-family:Jua}}h1{{font:400 88px/1.1 Jua;margin:0;padding-top:58px;letter-spacing:-1px}}p{{font:400 47px/1.2 Jua;margin:16px 0 0;color:#ffe48a}}
    .f{{position:absolute;left:50px;top:290px;width:980px;height:1590px;border:8px solid #14182a;border-radius:44px;overflow:hidden;background:#fff}}
    .h{{position:absolute;top:0;height:960px;width:482px;background-size:964px auto}}.h b{{position:absolute;left:50%;bottom:34px;transform:translateX(-50%);white-space:nowrap;background:#14182a;border-radius:99px;padding:10px 30px;font:400 40px Jua}}
    .c{{position:absolute;left:0;right:0;top:960px;bottom:0;border-top:8px solid #14182a;background:#fff}}.c img{{position:absolute;left:0;top:28px;width:964px}}</style>
    <h1>진짜 날씨가 게임 속으로</h1><p>기상청 날씨와 실제 바다 수온을 반영해요</p>
    <div class=f><div class=h style="left:0;border-right:4px solid #14182a;background:url(data:image/png;base64,{b64(r)}) -30px -150px/964px auto"><b>비 오는 날</b></div><div class=h style="left:482px;border-left:4px solid #14182a;background:url(data:image/png;base64,{b64(s)}) -30px -150px/964px auto"><b>눈 오는 날</b></div><div class=c><img src="data:image/png;base64,{b64(u)}"></div></div>""")
    q.evaluate("document.fonts.ready");q.wait_for_timeout(600);q.screenshot(path='store/7.png')
S=[Image.open(f'store/{i}.png').convert('RGB').resize((540,960),1) for i in range(1,9)];W=Image.new('RGB',(2220,1940),'white')
for i,x in enumerate(S):W.paste(x,(560*(i%4),980*(i//4)))
W.save('스토어 스크린샷 시안.png')
