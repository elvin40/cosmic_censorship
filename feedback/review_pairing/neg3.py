"""Refinement of negative eigenvalues found in hsearch.jsonl: args t b x sd n Ns... Data and direction fixed as functions."""
from hsearch import *
t,b,x,sd,n=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]);r=[r for r in map(json.loads,open('hsearch.jsonl')) if (r['t'],r['b'],r['x'],r['sd'])==(t,b,x,sd)][0];c=np.array(r['c']);d0=None
for N in map(int,sys.argv[6:]):
    v=gr(b,N);h=c@base(b,v);h=h*thr(v,h,1e-10)*x;nc=v[min(allK(v,h/x*(1+1e-8))[1],N)]
    if d0 is None: l,e,K,d=small(v,h,n,True);v0,d0=v,d/np.abs(d).max();print('N',N,'eig',l,'support',v[np.abs(d0)>.05][[0,-1]])
    q=CSp(v) if 0 else np.interp(v,v0,d0);a=q@grad(v,h+1e-40j*q,0j*v)[1].imag/1e-40;w=q@grad(v,1e-40j*q,0j*v)[1].imag/1e-40
    print(t,b,x,'N',N,'critical ray %.4f'%nc,'fixed direction H %.5g H2 %.5g ratio %.4f'%(a,w,a/w),flush=True)
