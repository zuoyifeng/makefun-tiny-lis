import bisect,os
g=os.getenv
d=g('MAKEFUN_INPUT_DIR','/input')
o=g('MAKEFUN_OUTPUT_DIR','/output')
n=os.listdir(d)[0]
t=[*map(int,open(d+'/'+n).read().split())]
i=1
w=open(o+'/'+n[:-3]+'.out','w').write
for _ in range(t[0]):
 m=t[i];i+=1;s=[]
 for x in t[i:i+m]:j=bisect.bisect_left(s,x);s[j:j+1]=x,
 i+=m;w(f'{len(s)}\n')
