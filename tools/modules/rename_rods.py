import re
M={'아피수':'아비수','천년지기':'천년동무','은성산':'은별산','실스타':'실바람','유정바다':'우정바다','해돌':'해솔','다이화':'다올화','토너먼토':'토네이도','바낙수':'바람수','기가레온':'기가라온','시마나':'시나루','라디우스':'라디안','오시아':'오로라','존디온':'존디안','메이저크라프':'메이플크라프','크로스타':'크로바','엔이스':'엔젤스','다크혼':'다크문','퓨리우스':'퓨리온','야마카':'야무진','블랭크':'블랙','어글리스톡':'어울리스톡','아부가르샤':'아우가르샤','세인트크로아':'세인트로아','아오맥수':'아오해수','테일워커':'웨일워커','펜스':'펭스','가마카치':'가마까치'}
L=open('s2.html').read().split('\n');n=0;T=[]
for i,l in enumerate(L):
    if re.search(r"type:'[^']*대',fx:|^ROD_SKIN\.|ROD_SKIN=",l):
        def f(m):
            global n
            a=m.group(1);b=a
            for k,v in M.items():b=b.replace(k,v)
            if a!=b:n+=1
            if "type:" in l:T.append((a,b))
            return "name:'"+b+"'"
        L[i]=re.sub(r"name:'([^']*)'",f,l)
open('s2.html','w').write('\n'.join(L));print(n,len(T))
for a,b in T:print(a,'->',b)
s='\n'.join(L);print({k:s.count(k) for k in M if k in s});nm=[b for _,b in T];print(len(nm)==len(set(nm)))
