from bisect import*
from glob import*
for f in glob('/input/*'):
 n=open(f'/output/{f[7:-2]}out','w').write
 for f in [*open(f)][2::2]:
  i=[]
  for e in f.split():t=bisect_left(i,e:=int(e));i[t:t+1]=e,
  n(f'{len(i)}\n')