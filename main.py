from bisect import*
from glob import*
for f in glob('/input/*'):
 n=open(f'/output/{f[7:-2]}out','w').write
 for f in [*open(f)][2::2]:
  e=[]
  for t in f.split():i=bisect_left(e,t:=int(t));e[i:i+1]=t,
  n(f'{len(e)}\n')