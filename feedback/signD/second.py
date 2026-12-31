"""Second step for the rows of table 2.2 that survey.py had not finished."""
from core import *
for nm in ('css 0.3333333333','css 0.57613','css 0.69688','css 0.76559','rough 32','rough 35','long 3 1.8 .15','long 3 1.8 0'):
    b=make(nm,10.,.035); a=b.amean(); c=1.02*max(CE(b)[0],(1+a)/2,1-a if a>1/3 else 0); v=V(b,0.,.1 if nm[0]!='l' else .15); k=np.linalg.eigvals(v.square(v.mat(c))); k=k[np.argsort(-abs(k))][:3]; print(nm,'c0 %.3f'%c,np.round(k,2),flush=True)
