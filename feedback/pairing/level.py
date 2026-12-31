"""Level-set test (PAIRING.md 7): dK(V)[F(h0)] >= 0 for nondecreasing F? F = smooth steps at 15 quantiles of h0. All rays V with K>1e-4. value = dK[F]/ (max(F)-min(F)) relative to max over levels at that ray. Usage: level.py N nseeds
Also verifies the weak-field jump form (7.1)."""
import ev_lines as EL,dn,numpy as np,sys,csv
from convex import rnd
from multiprocessing import get_context
def weak(v,h,V):
    m=v<V-1e-12;w=v[m];x=(w[1:]+w[:-1])/2;d=np.diff(w);hx=np.interp(x,v,h);J=(V-np.minimum(x[:,None],x))**-2.-V**-2.;return .25*np.einsum('ij,i,j,ij',J,d,d,(hx[:,None]-hx)**2)
def job(a):
    sd,x,N=a;g=np.random.default_rng(sd)
    if sd<11: R,f=list(EL.L().values())[sd];v=np.linspace(0,R,N+1);h=f(v+1e-300)
    else: R=4.;v=np.linspace(0,R,N+1);h=rnd(g,v+1e-300)
    h=h*EL.thr(v,h)*x;best=(9.,0,0,0);e=1e-3*max(1-x,.01)*np.ptp(h);lv=np.unique(np.quantile(h,np.linspace(.04,.96,15)));K0=dn.run(v,h)[2];O=[]
    for q in lv:
        F=1/(1+np.exp(np.clip(-(h-q)/(.02*np.ptp(h)),-500,500)));O.append((dn.run(v,h+e*F)[2]-dn.run(v,h-e*F)[2])/(2*e))
    O=np.array(O)[:,N//12:];k=K0[N//12:];M=np.abs(O).max(0);M=np.where(k>1e-4,M,np.inf);Z=O/M;i=np.unravel_index(np.argmin(Z),Z.shape)
    return [sd,x,N,'%.5f'%Z[i],'%.4f'%((lv[i[0]]-h.min())/np.ptp(h)),'%.4f'%v[N//12+i[1]],'%.4g'%k[i[1]],'%.4f'%Z[:,-1].min()]
if __name__=='__main__':
    N,n=int(sys.argv[1]),int(sys.argv[2])
    for V in (1.,2.,3.):
        v=np.linspace(0,3,1501);h=EL.L()['control'][1](v+1e-300)*.003;print('weak form V',V,weak(v,h,V),'evolution',dn.run(v,h)[2][int(round(V*500))])
    with get_context('fork').Pool(4) as P,open('level_%d.csv'%N,'w',newline='') as fh:
        w=csv.writer(fh);A=[]
        for q in P.imap(job,[(k,x,N) for x in (.05,.8,.95) for k in range(n)]): w.writerow(q);fh.flush();A.append(q)
    A.sort(key=lambda q:float(q[3]));print('seed s/s* N min level V K min_at_last_ray');[print(*q) for q in A[:12]];print('negative:',sum(float(q[3])<-1e-3 for q in A),'of',len(A),{x:min(float(q[3]) for q in A if q[1]==x) for x in (.05,.8,.95)})
