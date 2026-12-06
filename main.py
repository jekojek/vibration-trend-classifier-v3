import os,json
from statistics import median as m
for f in os.scandir(os.getenv('MAKEFUN_INPUT_DIR','/input')):
 d=json.load(open(f));t=d['timestamps'];v=d['values'];z=min(.3,m(v)*.4);t,v=zip(*[(x,y)for x,y in zip(t,v)if y>z]);n=len(t);o=None;l=0
 if n<15 or t[-1]-t[0]<14:l=1
 else:
  e=[sorted(v[max(0,i-2):i+3])[-2]for i in range(n)];b=m(e[:n//2]);l=2 if m(e[-5:])<max(e)*.75 else 3 if m(e[-5:])>m(e[-max(10,n//4):-5])*1.15 else 4
  h=[i for i in range(6,n-2)if t[i]-t[0]>=10 and min(e[i:i+3])>b*(1.3 if l==3 else 1.15)]
  if h:
   j=max(i for i in h if e[i-1]<=b*1.15)if l==4 else h[0];o=(t[j-1]+t[j])/2
  else:l=0
 open(os.getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+f.name[:-3]+'.out','w').write(json.dumps(dict(label=['no_change','insufficient_data','spike_recovery','sustained_rise','step_stable'][l],onset_time=o)))
