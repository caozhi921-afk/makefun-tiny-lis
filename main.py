from bisect import*
from glob import*
for f in glob('/input/*'):
 w=open(f'/output/{f[7:-2]}out','w').write
 for f in [*open(f)][2::2]:
  t=[]
  for x in f.split():i=bisect_left(t,x:=int(x));t[i:i+1]=x,
  w(f'{len(t)}\n')