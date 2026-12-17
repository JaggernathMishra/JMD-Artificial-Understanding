import json,sys
f=lambda x:(3*x+2)%7
t={x:f(x) for x in range(7)}
p=[(a,b) for a in range(7) for b in range(7) if all((a*x+b)%7==y for x,y in t.items())]; assert len(p)==1
a,b=p[0]; rows=[dict(x=x,y=f(x),A=t[min(t,key=lambda k:abs(k-x))],B=(a*x+b)%7) for x in range(21)]
print(sys.version);print(p);print(json.dumps(rows));print([(sum(r[k]==r['y'] for r in s),len(s)) for s in [rows[:7],rows[7:]] for k in ['A','B']])
