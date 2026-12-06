import json,os
from statistics import median as m
L='no_change insufficient_data spike_recovery sustained_rise step_stable'.split()
for f in os.scandir(os.getenv('MAKEFUN_INPUT_DIR')):
 d=json.load(open(f));t,v=d['timestamps'],d['values'];n=len(v);h=n//2
 e=m(v);a=[t[i]for i in range(n)if v[i]>.3]
 if len(a)<15 or a[-1]-a[0]<14:l=1;o=None
 else:
  b=m(v[:h]);y=m(v[h:]);x=max(v);j=v.index(x)
  if x>1.8*b and m(v[-3:])<.6*x:l=2;o=t[j]
  elif y<1.15*b or sum((v[i]<e)!=(v[i-1]<e)for i in range(1,n))>20:l=0;o=None
  else:o=t[next((i for i in range(n-9)if min(v[i:i+10])>1.1*b),0)];l=3 if x>1.5*y else 4
 json.dump({'label':L[l],'onset_time':o},open(os.getenv('MAKEFUN_OUTPUT_DIR')+'/'+f.name[:-2]+'out','w'))
