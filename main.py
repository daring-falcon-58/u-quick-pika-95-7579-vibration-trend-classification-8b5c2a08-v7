import json,os
def c(t,v):
 s=sorted(v);g=-1;r=1
 for i in range(3,len(s)-4):
  q=s[i+1]/s[i]
  if q>r:r=q;g=i
 k=s[g]if r>1.55 else-1
 a=[(y,x)for y,x in zip(v,t)if y>k]
 m=len(a)
 if m<15 or a[-1][1]-a[0][1]<14:return'insufficient_data',None
 u=m//6;q=[sorted(a[i*u:i*u+u])[u//2][0]for i in range(6)]
 R=max(q)/min(q)
 if R<1.271:return'no_change',None
 for i in range(5):
  if q[i+1]>q[i]*R**.5:
   return('spike_recovery'if q[-1]<=.75*max(q)else'step_stable'),[x for y,x in a[i*u:]if y>=(q[i]*q[i+1])**.5][0]
 return'sustained_rise',[x for y,x in a[u:]if y>=q[1]*R**.15][0]
if __name__=='__main__':
 f=os.listdir('/input')[0]
 l,o=c(*json.load(open('/input/'+f)).values())
 json.dump({'label':l,'onset_time':o},open('/output/'+f[:-2]+'out','w'))
