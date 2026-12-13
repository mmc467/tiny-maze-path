import os
E=os.getenv;i=E('MAKEFUN_INPUT_DIR','/input');o=E('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(i)[0];t=open(i+'/'+f).read().split();p=1;r=''
for _ in[0]*int(t[0]):
 R,C=map(int,t[p:p+2]);g=bytearray('#'.join(t[p+2:p+2+R]),'u8');p+=R+2
 e=g.find(69);q={g.find(83)};d=0
 while q and e not in q:
  for y in q:g[y]=35
  d+=1;q={y for x in q for y in(x-1,x+1,x-C-1,x+C+1)if-1<y<len(g)and g[y]!=35}
 r+=f'{d if q else-1}\n'
open(o+'/'+f[:-2]+'out','w').write(r)
