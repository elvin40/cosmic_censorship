"""Rates and signs of the leading multipliers of P-Q and P over 8 half periods. usage: rates1.py names"""
from budget import *
for nm in sys.argv[1:]:
    b=mk(nm); one=np.ones(len(b.x)); Y=np.stack([one,one],1); pr=None
    for c in range(int(os.environ.get('REP','8'))):
        lg=np.zeros(2)
        for i in range(b.n): O=b.ops(i+.5); A=O['T']+O['K']; Y=np.stack([cn(A,b.dt,Y[:,0]),cn(A+O['Km'],b.dt,Y[:,1])],1); s=abs(Y).max(0); Y/=s; lg+=np.log(s)
        j=abs(Y).argmax(0); sg=[np.sign(Y[j[k],k]*pr[j[k],k]) if pr is not None else 0 for k in (0,1)]; pr=Y.copy(); print(nm,c,'rates P-Q, P',lg/b.H,'signs of the multipliers',sg,flush=True)
