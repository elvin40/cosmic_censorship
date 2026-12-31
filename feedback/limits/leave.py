"""Smooth data next to a rough self-similar interior (K=k2=.1,.2). Datum of ../sharp2/kmol.py convolved with a Gaussian of width w around the rough cone r=1.
A: s=1, ray v=1: U1=d theta/d sigma at that ray against t=-log r(y,1); predicted log-slope 2K-1 (homogeneous rate of eq. (3.1), m=1). B: center: local slope S of K_c against log 1/(1-y), exact value kappa=K/(1-K); label where |S-kappa|>.3 kappa.
C: s=s0 (threshold), first singular ray V: sup over -0.2<=sigma<=0 of |theta|,|theta_sigma|,|theta_sigsig| on cones, against t. One line per job; done jobs are skipped (json per job)."""
import sys,os,json;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../sharp2')
from kmol import *
@nb.njit(cache=True)
def cones(v,h0,ys,jV):
    """evolve; at cone indices ys return r and h arrays; also Kc"""
    N=len(v);h=h0.copy();K=np.zeros(N);a=np.zeros(N);b=np.zeros(N);c=np.zeros(N);e=np.zeros(N);o=np.zeros(3);Kc=np.full(N,np.nan);Kc[0]=0
    Rr=np.full((len(ys),N),np.nan);H=np.full((len(ys),N),np.nan);T=np.full((len(ys),N),np.nan);q=0
    for i in range(jV):
        if q<len(ys) and ys[q]==i:
            r=0.;I=0.;Rr[q,i]=0;H[q,i]=h[i];T[q,i]=0
            for j in range(i+1,N):
                dr=(v[j]-v[j-1])*(np.exp(-K[j])+np.exp(-K[j-1]))/2;r+=dr;I+=dr*(h[j]+h[j-1])/2;Rr[q,j]=r;H[q,j]=h[j];T[q,j]=h[j]-I/r
            q+=1
        dn.rhs(v,h,K,i,N,a,b,o)
        if not np.isfinite(o[0]) or o[0]>=.9999: break
        d=v[i+1]-v[i];dn.rhs(v,h+d*b,K+d*a,i+1,N,c,e,o)
        for j in range(i+1,N): h[j]+=d*(b[j]+e[j])/2;K[j]+=d*(a[j]+c[j])/2
        Kc[i+1]=K[i+1]
    return Rr,H,T,Kc
def sig(R,T,n,smin=-.2):
    """sup of |theta|,|theta_s|,|theta_ss| on smin<=s<=0, s=log(r/r_n), smoothing spline on 40 even points"""
    s=np.log(R/R[n]);g=np.isfinite(s);x=np.linspace(smin,.02,45)
    if g.sum()<30 or s[g][-1]<.02: x=np.linspace(smin,0,41)
    k=(s>smin*1.3)&g
    if k.sum()<25: return [np.nan]*3
    p=np.polynomial.chebyshev.Chebyshev.fit(s[k],T[k],min(9,k.sum()//3));z=np.linspace(smin,0,200);return [float(np.abs(p.deriv(m)(z) if m else p(z)).max()) for m in range(3)]
def job(a):
    K,w,N=a;fn='out/%g_%g_%d.json'%a
    if os.path.exists(fn): return json.load(open(fn))
    f=mol(K,w);R=1.6;kap=K/(1-K);out=dict(K=K,w=w,N=N)
    v=dn.grid(R,N,1.,w*.3,.85);n=int(np.argmin(abs(v-1)));v[n]=1.;h=f(v)
    ys=np.unique([int(np.argmin(abs(1-v[:n]-d))) for d in np.geomspace(.6,.5*w,40)]);Rr,H,T,Kc=cones(v,h,ys,n)
    A=[]
    for q,i in enumerate(ys):
        if not np.isfinite(Rr[q,n]) or n-i<8: continue
        s=np.log(Rr[q]/Rr[q,n]);m=slice(n-2,n+3);A.append((float(-np.log(Rr[q,n])),float(np.polyfit(s[m],T[q][m],2)[1]),float(1-v[i])))
    out['A']=A
    d=np.geomspace(.5,.05*w,120);Ki=np.interp(1-d,v[:n+1],Kc[:n+1]);S=np.gradient(Ki,-np.log(d));bad=np.where(abs(S-kap)>.3*kap)[0];bad=[b for b in bad if d[b]<.1];out['exit']=float(d[bad[0]]) if bad else None
    i=int(np.argmin(abs(1-v[:n]-(out['exit'] or w))));Rq=cones(v,h,np.array([i]),n)[0];out['r_exit']=float(Rq[0,n])
    # C
    v=np.unique(np.r_[np.linspace(0,R,401),1+w*np.linspace(-8,8,401)]);v=v[v>=0]
    for it in range(5):
        h=f(v);t=EL.thr(v,h,1e-15);c=v[np.nanargmax(dn.run(v,h*t)[2])];v=dn.grid(R,N,c,max(w,1e-3)*10.**-(.5+.5*it),.8)
    h=f(v);s0=EL.thr(v,h,1e-15);n=int(np.nanargmax(dn.run(v,h*s0)[2]));V=v[n];ys=np.unique([int(np.argmin(abs(V-v[:n]-d))) for d in np.geomspace(.9*V,3e-3,45)]);Rr,H,T,Kc=cones(v,h*s0,ys,n)
    out.update(s0=float(s0),V=float(V),C=[(float(-np.log(Rr[q,n])),*sig(Rr[q],T[q],n)) for q in range(len(ys)) if np.isfinite(Rr[q,n]) and Rr[q,n]>0]);json.dump(out,open(fn,'w'));return out
if __name__=='__main__':
    os.makedirs('out',exist_ok=True);J=[(K,w,N) for N in (800,1600) for K in (.1,.2) for w in (1e-2,3e-3,1e-3,3e-4,1e-4)]
    with get_context('fork').Pool(8) as P,open('leave.log','w') as fh:
        for o in P.imap(job,J):
            K,w=o['K'],o['w'];A=np.array(o['A']);T=np.log(1/w)/(1-K);g=(A[:,0]>A[0,0]+.5)&(A[:,2]>3*w);sl=np.polyfit(A[g,0],np.log(abs(A[g,1])),1)[0] if g.sum()>3 else np.nan;C=np.array(o['C']);late=C[C[:,0]>C[0,0]+2]
            print('K %.1f w %.0e N %d | A slope %.3f (pred %.3f) U1 first %.1f | exit label/w %s, r_exit/w^(1/(1-K)) %.3f | s0 %.5f V %.4f | collar sup th,th_s,th_ss: first %.2f %.1f %.0f, max for t>t0+2 %.2f %.2f %.1f'%(K,w,o['N'],sl,2*K-1,A[0,1],'%.2f'%(o['exit']/w) if o['exit'] else 'none',o['r_exit']/w**(1/(1-K)),o['s0'],o['V'],*C[0,1:],*np.nanmax(late[:,1:],0)),file=fh,flush=True)
