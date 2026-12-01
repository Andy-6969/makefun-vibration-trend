import json,os
n,=os.listdir('/input');t,v=json.load(open('/input/'+n)).values()
A=[(x,y)for x,y in zip(t,v)if y>.2];T=A[-1][0]
M=lambda a:sorted(a)[len(a)//2]
K=[x for x in t if len(str(x))>10]
L='insufficient_data';u='null'
if len(A)>14<=T-A[0][0]:
 if K:
  u=K[0];s=T-u;P=[y for x,y in A if x>=u];e=M(P[-5:])
  if s<14:u='null'
  elif 2*e<sorted(P)[-3]+M([y for x,y in A if x<u]):L='spike_recovery'
  else:L=['step_stable','sustained_rise'][e>1.2*M([y for x,y in A if u+s/3<=x<T-s/3]or[e])]
 elif min(y for x,y in A[-2:])<1.3*sorted(y for x,y in A[:-6])[-len(A)//10]:L='no_change'
open('/output/'+n[:-2]+'out','w').write('{"label":"%s","onset_time":%s}'%(L,u))
