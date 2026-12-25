import sys;sys.path.insert(0,'/tmp/st')
from playwright.sync_api import sync_playwright
from PIL import Image
F='/home/claude/boihpihing-app/ios/fonts/'
H="for(const e of document.querySelectorAll('.modal'))e.hidden=true"
def route(pg):
    pg.route('**/fonts.googleapis.com/**',lambda r:r.fulfill(body=open(F+'fonts.css').read().replace('url(','url(https://fonts.gstatic.com/x/'),content_type='text/css',headers={'access-control-allow-origin':'*'}))
    pg.route('**/fonts.gstatic.com/**',lambda r:r.fulfill(path=F+r.request.url.split('/')[-1],headers={'access-control-allow-origin':'*'}))
def build(src='/home/claude/s2/preview_card.html',home=True,extra=''):
    s=open(src).read();k="}\n</script>\n</body>";i=s.rfind(k)
    if home and 'const HOM=' not in s:
        s=s[:i]+open('/home/claude/s2/home2.js').read()+s[i:];s=s.replace('</style>\n</head>',open('/home/claude/s2/home2.css').read()+'</style>\n</head>',1);i=s.rfind(k)
    s=s[:i]+"window.__D={goPoint,openSpots:()=>openSpots(),save,KRM,POINTS,WX_REGIONS,LM,lmGo,FISH,HOM:typeof HOM!=='undefined'?HOM:0,homSet:v=>homSet(v),st:()=>st,g:id=>document.getElementById(id)};"+extra+s[i:]
    open('/tmp/st/pv.html','w').write(s)
