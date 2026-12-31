"""Exponent p in kappa(y,V) >= c exp(pK) at fixed labels (y,V), cone y before the first singular ray. Exact s-derivatives (pairing/jet.py scheme, all cones kept).
ploc = K_ss/K_s^2 (exp(-pK) is concave in s where ploc>=p); inf over labels with K>=K0. Also direction d=h+0.3*w, w random. Lines of gap.py. columns after the three K0 blocks: max of F_ss/abs(F_s) (F=exp(-K); concave if <=0), K there, cell; then min kappa/(exp(K)-1); max K. labels.csv"""
import sys;from gap import *
import jet
@nb.njit(error_model='numpy')
def run(v,h0,d0,yend):
    N=len(v);h=np.zeros((3,N));h[0]=h0;h[1]=d0;K=np.zeros((3,N));A=np.full((3,N,N),np.nan);a=np.zeros((3,N));b=np.zeros((3,N));c=np.zeros((3,N));e=np.zeros((3,N));n=0
    for i in range(yend):
        A[:,i]=K;n=i
        if i==N-1: break
        jet.rhs(v,h,K,i,N,a,b);d=v[i+1]-v[i];jet.rhs(v,h+d*b,K+d*a,i+1,N,c,e)
        if not np.isfinite(c.sum()+e.sum()): break
        for z in range(3):
            for j in range(i+1,N): h[z,j]+=d*(b[z,j]+e[z,j])/2;K[z,j]+=d*(a[z,j]+c[z,j])/2
        if K[0,-1]>40: break
    return A,n
def job2(a):
    k,x,N,dr=a;n,(R,f)=lines(k);v0=np.linspace(0,R,801);h0=f(v0+1e-300);t0=EL.thr(v0,h0,1e-9);z=EL.dn.run(v0,h0*t0*(1+1e-6));c=v0[max(z[1]-1,1)]
    v=EL.dn.grid(R,N,c,3e-3,.6);h=f(v+1e-300);t=EL.thr(v,h,1e-13);H=h*t*(1+x);z=EL.dn.run(v,H,.98);yend=min(z[1],N) if z[0] else N
    d=H if not dr else H+.3*np.abs(H).max()*np.cos(np.pi*v/R*np.random.default_rng(dr).uniform(0,8)+1)
    A,m=run(v,H,d,yend);K,K1,K2=A;o=[]
    with np.errstate(all='ignore'):
        p=2*K2/K1**2;kap=K1;mask=np.isfinite(p)&(np.arange(N)>=np.arange(N)[:,None]+2)&(np.arange(N)[:,None]<yend-1)&(np.arange(N)[:,None]>N//50)
        for K0 in (.3,1.,2.,3.):
            q=mask&(K>=K0)
            if not q.any(): o+=['','',''];continue
            P=np.where(q,p,9e9);i=np.unravel_index(np.argmin(P),P.shape);o+=['%.4f'%P[i],'%.3g'%K[i],'%.3g'%np.where(q,kap*np.exp(-1.6*K),9e9).min()]
        e=np.where(mask&(K>1e-2),kap/np.expm1(K),9e9).min()
    G=np.where(mask&(K>1e-2),(K1**2-2*K2)/np.abs(K1),-9e9);i=np.unravel_index(np.argmax(G),G.shape)
    return [n,dr,x,N,'%.4f'%c]+o+['%.4g'%G[i],'%.3g'%K[i],'%d:%d'%i,'%.4f'%e,'%.3g'%np.nanmax(np.where(mask,K,np.nan))]
if __name__=='__main__':
    fn=H+'/labels.csv';done={tuple(q[:4]) for q in csv.reader(open(fn))} if os.path.exists(fn) else set()
    J=[(k,x,N,dr) for N in (300,600) for dr in (0,1) for x in (-1e-3,1e-4,.1) for k in range(48) if (lines(k)[0],str(dr),str(x),str(N)) not in done]
    with get_context('fork').Pool(int(sys.argv[1])) as P,open(fn,'a',newline='') as fh:
        w=csv.writer(fh)
        for q in P.imap_unordered(job2,J): w.writerow(q);fh.flush()
