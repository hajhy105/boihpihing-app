import json,re
A=json.load(open('/home/claude/s2/lm/marks.json'));p='/home/claude/s2/s2.html';s=open(p).read();L=s.split('\n')
for i,l in enumerate(L):
    if l.startswith('const LM_SRC={'):L[i]="const LM_SRC={"+','.join("%s:['%s','data:image/png;base64,%s']"%(k,v[0],v[1]) for k,v in A.items())+"};"
    if l.startswith('const LM_OBJ={'):L[i]="const LM_OBJ={"+','.join("%s:'data:image/png;base64,%s'"%(k,v[2]) for k,v in A.items())+"};"
s='\n'.join(L)
if 'LM_SIGN' not in s:
    def rep(a,b):
        global s
        assert s.count(a)==1,a[:60];s=s.replace(a,b)
    rep("  x.drawImage(im,0,oy,dw,dh);x.globalAlpha=1;return true}","""  x.drawImage(im,0,oy,dw,dh);
  /* 간판 글씨는 도트에 굽지 않고 화면 해상도 그대로 선명하게 */
  const G=LM_SIGN[id];if(G){x.save();x.fillStyle='#fff';x.textAlign='center';x.textBaseline='middle';x.font=`${G[3]*k}px Jua,sans-serif`;x.fillText(G[0],G[1]*k,oy+(G[2]+120)*k,54*k);x.restore()}
  x.globalAlpha=1;return true}""")
    rep("function lmDraw(x,id,w,h,a){","const LM_SIGN={boryeong:['보령해저터널',42.5,20,8.6]}; /* [글씨, 가운데 x, y(160×80 기준), 크기] */\nfunction lmDraw(x,id,w,h,a){")
    # 첫 화면은 기기 해상도로 그려서 도트 크기가 고르게
    rep("drawMenu=function(){if(!mctx)return;const w=Math.ceil(innerWidth/PXS),h=Math.ceil(innerHeight/PXS);","drawMenu=function(){if(!mctx)return;const MPX=1/Math.min(3,window.devicePixelRatio||1),w=Math.ceil(innerWidth/MPX),h=Math.ceil(innerHeight/MPX);")
    rep("mcv.style.width=(w*PXS)+'px';mcv.style.height=(h*PXS)+'px'}\n  const now=performance.now();if(now-LM.t0>3200)lmGo(LM.i+1);\n  const f=Math.min(1,(now-LM.fadeT)/700);","mcv.style.width=(w*MPX)+'px';mcv.style.height=(h*MPX)+'px';LM.key=''}\n  const now=performance.now();if(now-LM.t0>3200)lmGo(LM.i+1);\n  const f=Math.min(1,(now-LM.fadeT)/700),im0=LM.img[LM.order[LM.i]],key=f>=1&&im0&&im0.complete&&document.fonts.status==='loaded'?LM.i+'|'+w+'|'+h:'';if(key&&key===LM.key)return;LM.key=key;")
open(p,'w').write(s);print(len(s))
