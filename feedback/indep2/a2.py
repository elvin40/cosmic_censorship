import json,sys,numpy as np
from numpy.polynomial import polynomial as P
r=[x for x in map(json.loads,open('gap.jsonl')) if x['res']=='MID' and x['wid']<2e-7 and x['gap']>1e-3 and x['i']>=4.2]
i=np.array([x['i'] for x in r]); cj=P.polyfit(i-4.23,[x['j'] for x in r],2); ca=P.polyfit(i-4.23,[x['A'] for x in r],2)
w=float(sys.argv[1]); wid=float(sys.argv[2]); tol=float(sys.argv[3]); res=sys.argv[4]
print(json.dumps([[a,float(P.polyval(a-4.23,cj))-w,float(P.polyval(a-4.23,cj))+w,wid,tol,res,float(P.polyval(a-4.23,ca))] for a in map(float,sys.argv[5:])]))
