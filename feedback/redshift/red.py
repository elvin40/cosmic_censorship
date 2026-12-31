"""Bondi evolution of ../scan/ev.py (same scheme, same step control) with records.
run(r0,h0,us,jj,mth): labels v = initial radius. Returns code,(1 collapse,0 all rays arrived,9 undecided), n arrived, Gm=sup_u gb on outer ray, u of the sup, max mu,
U[v]=central time of arrival, Kc[v]=K at arrival, K=int (g-gb)/(2r) du along the ray (so dU/dv=2exp(-Kc)),
A[k,q,i]: snapshot at central time us[k], B[k,q,i]: snapshot on the cone that starts when ray jj[k] arrives; q=0..4: r,g,gb,K,h (nan if absent), GM[v]=sup_u gb on ray v."""
import os,sys,numpy as np,numba as nb
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../scan'))
from ev import geom,grid,G,gauss,bis
@nb.njit(cache=True,error_model='numpy')
def run(r,h,us,jj,mth=.99,cfl=8.):
    N=len(r);r=r.copy();h=h.copy();n=N;u=0.;pk=0.;Gm=0.;ug=0.;U=np.full(N,np.nan);Kc=np.full(N,np.nan);K=np.zeros(N)
    A=np.full((len(us),5,N),np.nan);B=np.full((len(jj),5,N),np.nan);ia=0;ib=0
    ph=np.empty(N);g=np.empty(N);gb=np.empty(N);p2=np.empty(N);g2=np.empty(N);b2=np.empty(N);r2=np.empty(N);h2=np.empty(N)
    code=9;GM=np.zeros(N)
    for it in range(60*N):
        mm,im,h0=geom(r,h,n,ph,g,gb); pk=max(pk,mm)
        if gb[n-1]>Gm: Gm=gb[n-1];ug=u
        if not np.isfinite(mm): break
        if mm>=mth: code=1;break
        if n<=4: code=0;break
        du=min(2*r[0]/((1+gb[0])/2),6*(r[1]-r[0]),2*cfl/N*r[n-1]/gb[n-1]*(N/n))
        for tr in range(40):
            for i in range(n):
                r2[i]=r[i]-du*gb[i]/2; h2[i]=h[i]+du*(g[i]-gb[i])*(h[i]-ph[i])/(2*r[i])
            s=1 if r2[0]<=.35*(r[1]-r[0]) else 0
            m2=geom(r2[s:],h2[s:],n-s,p2,g2,b2)[0]
            bad=False
            for i in range(s,n-1): bad|=r2[i+1]-r2[i]<.5*(r[i+1]-r[i])
            if not bad and (m2<.5 or abs(m2-mm)<.1*(1-mm)+.002): break
            du/=2
        o=N-n
        for i in range(n):
            if gb[i]>GM[o+i]: GM[o+i]=gb[i]
        ta=u+du*r[0]/(r[0]-r2[0]) if s else 0.
        if s: U[o]=ta;Kc[o]=K[o]+(ta-u)*(g[0]-gb[0])/(4*r[0])
        for i in range(s,n):
            a=r2[i]; k1=(g[i]-gb[i])/(2*r[i]);k3=(g2[i-s]-b2[i-s])/(2*a)
            h2[i]=h[i]+du/2*(k1*(h[i]-ph[i])+k3*(h2[i]-p2[i-s])); r2[i]=r[i]-du*(gb[i]+b2[i-s])/4; k2=K[o+i]+du*(k1+k3)/2
            j=ia
            while j<len(us) and us[j]<=u+du:
                w=(us[j]-u)/du;A[j,0,o+i]=r[i]+w*(r2[i]-r[i]);A[j,1,o+i]=g[i]+w*(g2[i-s]-g[i]);A[j,2,o+i]=gb[i]+w*(b2[i-s]-gb[i]);A[j,3,o+i]=K[o+i]+w*(k2-K[o+i]);A[j,4,o+i]=h[i]+w*(h2[i]-h[i]);j+=1
            if s and ib<len(jj) and jj[ib]==o:
                w=(ta-u)/du;B[ib,0,o+i]=r[i]+w*(r2[i]-r[i]);B[ib,1,o+i]=g[i]+w*(g2[i-s]-g[i]);B[ib,2,o+i]=gb[i]+w*(b2[i-s]-gb[i]);B[ib,3,o+i]=K[o+i]+w*(k2-K[o+i]);B[ib,4,o+i]=h[i]+w*(h2[i]-h[i])
            K[o+i]=k2
        while ia<len(us) and us[ia]<=u+du: ia+=1
        if s and ib<len(jj) and jj[ib]==o: ib+=1
        n-=s
        for i in range(n): r[i]=r2[i+s];h[i]=h2[i+s]
        u+=du
    return code,N-n,Gm,ug,pk,U,Kc,A,B,GM
E0=np.zeros(0);J0=np.zeros(0,dtype=np.int64)
def q(r,h,mth=.99): return run(r,h,E0,J0,mth)
if __name__=='__main__':                                         # checks: threshold; dU/dv=2exp(-Kc); mean of gb along a ray = 2v/U
    import time
    for N in (600,1200,2400):
        r=grid(3.,N);p=.227777427554514*.99;t=time.time();a=q(r,gauss(r,p,.35));t=time.time()-t
        U,K=a[5],a[6];d=np.diff(U)/np.diff(r)-np.exp(-K[1:])-np.exp(-K[:-1]);k=N-10
        print(N,'code',a[0],'G %.6f u* %.4f mu %.5f U(outer) %.7f'%(a[2],a[3],a[4],U[k-1]),'max|dU/dv-2e^-K| %.1e'%np.nanmax(abs(d[20:k])),'t %.3f'%t)
