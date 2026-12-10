# bisect keeps the smallest possible tails of increasing runs
import os,bisect as b
f=os.listdir('/input')[0]
i=map(int,open('/input/'+f).read().split())
s=''
for _ in[0]*next(i):
 d=[]
 for _ in[0]*next(i):
  x=next(i);j=b.bisect_left(d,x);d[j:j+1]=x,
 s+=f'{len(d)}\n'
open('/output/'+f[:-2]+'out','w').write(s)
