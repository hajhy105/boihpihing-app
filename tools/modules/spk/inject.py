p='/home/claude/s2/s2.html';s=open(p).read();J=open('/home/claude/s2/spk/spk.js').read();C=open('/home/claude/s2/spk/spk.css').read()
if '/*SPK-JS*/' in s:
    for t,x in(('JS',J),('CSS',C)):
        a,b='/*SPK-%s*/'%t,'/*/SPK-%s*/\n'%t;s=s[:s.index(a)]+x+s[s.index(b)+len(b):]
else:
    i=s.rfind("}\n</script>\n</body>");s=s[:i]+J+s[i:];i=s.index("</style>\n</head>");s=s[:i]+C+s[i:]
open(p,'w').write(s)
