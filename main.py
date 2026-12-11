import bisect,os
g=os.getenv
d=g('MAKEFUN_INPUT_DIR','/input')
o=g('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(d)[0]
a=[*map(int,open(f'{d}/{f}').read().split())]
i=1
w=open(f'{o}/{f[:-3]}.out','w').write
for _ in range(a[0]):
 n=a[i];i+=1;t=[]
 for x in a[i:i+n]:
  j=bisect.bisect_left(t,x);t[j:j+1]=x,
 i+=n;w(f'{len(t)}\n')
