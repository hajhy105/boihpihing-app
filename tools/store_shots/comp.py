from h import *
import base64
C=[('1','전국 27개 지역','실제 낚시 포인트 131곳으로 떠나요','#2f7fc4'),('together','한자리에서 다 같이!','한 채널에 최대 8명, 이모티콘으로 인사해요','#1f6fb0'),('rods','골라 쓰는 낚싯대 36종','노리는 물고기에 맞춰 골라요','#8a4a1e'),('catch','묵직한 손맛, 크기 등급까지','바다·민물 어종 91종','#c4552a'),
('hangang','한강 야경 보며 밤낚시','시간이 흐르면 풍경도 바뀌어요','#1b2452'),('board','조황도 비법도 나눠요','사진 올리고 자랑하는 게시판','#6a4a9c'),('yedang','민물은 찌올림의 순간','붕어·잉어·배스·쏘가리','#2f6b52'),('grill','잡은 물고기는 주방으로','굽고, 튀기고, 회 뜨고','#7a3a22')]
EX={'together','board'}
FC=open(F+'fonts.css').read().replace('url(','url(https://fonts.gstatic.com/x/')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page(viewport={'width':1080,'height':1920});route(pg);S=[]
    for i,(n,a,t,c) in enumerate(C,1):
        im=base64.b64encode(open(f'/tmp/st/raw/{n}.png','rb').read()).decode()
        pg.set_content(f"<style>{FC}body{{margin:0;width:1080px;height:1920px;background:{c};overflow:hidden;text-align:center;color:#fff}}h1{{font:400 88px/1.1 Jua;margin:0;padding-top:58px;letter-spacing:-1px}}p{{font:400 47px/1.2 Jua;margin:16px 0 0;color:#ffe48a}}em{{position:absolute;right:30px;top:256px;font:400 24px Jua;opacity:.75}}img{{position:absolute;left:50px;top:290px;width:964px;border:8px solid #14182a;border-radius:44px}}</style><h1>{a}</h1><p>{t}</p>{'<em>예시 화면</em>' if n in EX else ''}<img src='data:image/png;base64,{im}'>")
        pg.evaluate("document.fonts.ready");pg.wait_for_timeout(500);print(pg.evaluate("[document.querySelector('h1').scrollWidth,document.querySelector('h1').offsetHeight,document.querySelector('img').getBoundingClientRect().bottom]"))
        f=f'/tmp/st/store/{i}.png';pg.screenshot(path=f);S.append(Image.open(f).convert('RGB').resize((540,960),1))
    W=Image.new('RGB',(4*560-20,2*980-20),'white')
    for i,x in enumerate(S):W.paste(x,(560*(i%4),980*(i//4)))
    W.save('/tmp/st/스토어 스크린샷 시안.png')
