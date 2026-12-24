import re
p='/home/claude/s2/s2.html';s=open(p).read();J=open('krmap.js').read().replace('__MAP__',open('map.b64').read());C=open('krmap.css').read()
a,b='/*KRMAP-JS*/','/*/KRMAP-JS*/';J=a+'\n'+J+b+'\n';c,d='/*KRMAP-CSS*/','/*/KRMAP-CSS*/';C=c+'\n'+C+d+'\n'
if a in s:s=s[:s.index(a)]+J+s[s.index(b)+len(b)+1:];s=s[:s.index(c)]+C+s[s.index(d)+len(d)+1:]
else:
    i=s.rfind("}\n</script>\n</body>");s=s[:i]+J+s[i:];i=s.index("</style>\n</head>");s=s[:i]+C+s[i:]
    for x in("    toast(`🎉 ${esc(e.nick||'낚시꾼')}님이","try{toast(`🟤 ${m.nick||'낚시꾼'}님이"):
        assert s.count(x)==1;s=s.replace(x,x.replace("toast(","if($('spotScreen').hidden)toast("))
open(p,'w').write(s)
