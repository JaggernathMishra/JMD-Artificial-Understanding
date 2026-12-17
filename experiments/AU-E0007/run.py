import itertools,json,sys
from collections import defaultdict
N=(0,5,10,15)
def bit(h,x):return h>>x&1
def paths(obs,known,active,w=1):
    s=[h for h in N if all(bit(h,x)==bit(obs,x) for x in known)]
    if not s:yield len(known),w;return
    u=set(range(4))-set(known)
    if not u:yield None,w;return
    a=[x for x in u if len({bit(h,x) for h in s})==1]
    choices=a if active and a else sorted(u)
    for x in choices:yield from paths(obs,known+[x],active,w/len(choices))
rows=[]
for p in (0,.05,.1,.2):
 for active in (False,True):
  for inside in (False,True):
   truths=[h for h in range(16) if (h in N)==inside]; hist=defaultdict(float)
   for h,m,x in itertools.product(truths,range(16),range(4)):
    k=m.bit_count(); weight=p**k*(1-p)**(4-k)/len(truths)/4
    for n,w in paths(h^m,[x],active):hist[str(n)]+=weight*w
   rate=sum(v for k,v in hist.items() if k!='None'); mean=sum(int(k)*v for k,v in hist.items() if k!='None')/rate if rate else None
   rows.append(dict(p=p,active=active,inside=inside,rate=rate,mean=mean,hist=dict(hist)))
print(json.dumps(dict(python=sys.version,rows=rows)))
