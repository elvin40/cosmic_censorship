"""Zoom of the phase map: usage zoom.py i0 i1 j0 j1 m  (coordinates of the n=8 Lambert grid)."""
from look import *; import time
def K(a):
    try: q=crit(pt(*a),N=600,tols=(1e-12,)); return a,q
    except Exception as x: return a,None
def run(i0,i1,j0,j1,m):
    I=np.linspace(i0,i1,m);J_=np.linspace(j0,j1,m)
    with get_context('fork').Pool(14) as P: R=dict(P.imap_unordered(K,[(i,j) for i in I for j in J_]))
    f=lambda g,s:'\n'.join(' '.join(s%g(R[i,j]) if R[i,j] else '   ' for j in J_) for i in I)
    print('i',np.round(I,4),'j',np.round(J_,4)); print('phase %\n'+f(lambda q:100*(q.get('q') if q.get('q') is not None else np.nan)/P0,'%4.0f')); print('A\n'+f(lambda q:q['A'],'%7.4f')); print('us\n'+f(lambda q:q['us'],'%6.3f')); print('triple found\n'+f(lambda q:q.get('tr',0),'%2d'),flush=True); return R
if __name__=='__main__': a=[float(x) for x in sys.argv[1:]]; run(*a[:4],int(a[4]))
