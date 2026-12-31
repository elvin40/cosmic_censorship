"""locate all zeros of det M: Newton from a lattice of starts with deflation of known zeros; smin of the full (4 equation) system separates modes from false zeros. args file K hi"""
import os; os.environ['OMP_NUM_THREADS']=os.environ['VECLIB_MAXIMUM_THREADS']='1'
from modes import *; from multiprocessing import get_context
f,K,lo,hi=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]); s,u=mk_(f,K); t=Two(K,ln=s.ln,xm=s.xm); u,_,_=t.newton(u,verb=False); H=u[-1]
def go(z):
    try:
        for i in range(25):
            M=square(s,mat(s,u,z)); D=(square(s,mat(s,u,z+1e-4))-square(s,mat(s,u,z-1e-4)))/2e-4; st=1/np.trace(np.linalg.solve(M,D)); st*=min(1,.25/abs(st)); z=z-st
            if not (0<z.real<hi+1): return None
            if abs(st)<1e-8: return z,smin(s,mat(s,u,z))
    except Exception: pass
if __name__=='__main__':
    S=[complex(a,o*np.pi/H) for a in np.arange(lo,hi,.3) for o in (.03,.5,.97)]; Z=[]
    with get_context('fork').Pool(6) as P:
        for r in P.imap(go,S,chunksize=1):
            if r and all(abs(r[0]-q)>1e-5 and abs(np.conj(r[0])-q)>1e-5 for q,_ in Z): Z.append(r); print(f,'K',K,'zero',np.round(r[0],6),'frequency/(pi/H) %.4f'%(r[0].imag*H/np.pi),'smin of the full system %.1e'%r[1],flush=True)
