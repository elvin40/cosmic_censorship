"""Exact scalar equation of the added mass.  psi=c h+rho, q_t[rho]=0, q_t = response of log(1+a_C) at fixed label and radius, h = background (amplitude axis).
Time step tau=H/NS*r, E_n = exact linear map.  E_n h_n = G_n h_{n+1}+d_n (q d_n=0);  c_{n+1}=G_n c_n+sum_{m<n} K_nm c_m,  K_nm=q_{n+1}[E_n R(n,m+1)d_m]/q_{n+1}[h_{n+1}].
Certificate (Theorem): g_n=G_n-sum_m K^-_nm/prod_{j=m}^{n-1}g_j >0 for all n  =>  c_{n+1}>=g_n c_n.  Rate needed: mean log g/tau > 1-kappa.
usage: kern.py name [name ...]   (backgrounds read where they are stored; result res/<name>.npz)"""
import os,sys; sys.dont_write_bytecode=True; os.environ.setdefault('OMP_NUM_THREADS','4')
D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../zero_number']
import numpy as np, time, count
count.G.update({'../../solution_6/st/s6A':(1200,52,12,.0015)}); NS=count.NS
def qrow(b,i):
    o=b.o; th=b.th[i]; g=(1+b.a[i])*b.B[i]; Ga=o.I[-1]*0; W=2*th*o.xi; G1=(o.I[-1]*W)@(np.eye(b.nx)-o.A); wt=o.A[-1]*g/b.B[i][-1]; return G1-((wt@o.I)*W)@(np.eye(b.nx)-o.A)     # m at x=1: Gamma-int G Gamma/B
def build(nm):
    f=D+'/res/%s.npz'%os.path.basename(nm)
    b=count.BG(nm,'C'); nx,st=b.nx,b.st; C=np.eye(nx); C[:,0]-=1; E=np.zeros((NS,nx,nx))
    for j in range(NS):
        M=np.eye(nx)
        for i in range(j*st,(j+1)*st): M=b.step(i)@M
        E[j]=C@M
    h=np.array([b.hs[j*st]-b.hs[j*st][0] for j in range(NS+1)]); Q=np.array([qrow(b,j*st) for j in range(NS+1)]); sg=np.sign(h[-1]@h[0]); a=b.a[::st,-1]; return b,E,h,Q,sg,a
def kernel(E,h,Q,sg,r,T,axis=None):
    """T steps; time index n -> phase n*r mod NS; factor sg per half period is included"""
    A=h if axis is None else axis; nx=E.shape[1]; L=NS//r; P=[]
    for j in range(L):
        M=np.eye(nx)
        for i in range(j*r,(j+1)*r): M=E[i]@M
        P.append(M)
    G=np.zeros(T); K=np.zeros((T,T)); W=np.zeros((nx,T)); s=np.zeros(T)          # columns of W scaled by exp(-s)
    for n in range(T):
        j=n%L; e=A[j*r]; k=(j+1)*r; f=A[k]; q=Q[k]/(Q[k]@f); Y=P[j]@np.c_[W[:,:n],e]; be=q@Y; Y=Y-np.outer(f,be); G[n]=be[-1]; K[n,:n]=be[:-1]*np.exp(s[:n]) if n else 0; W[:,:n+1]=Y; z=np.maximum(abs(Y).max(0),1e-300); s[n]=0; W[:,:n+1]/=z; s[:n+1]+=np.log(z)
        if j==L-1: W[:,:n+1]*=sg                                                   # h(t+H)=sg h(t); the axis restarts as h(0), so the carried part is multiplied by sg
    return G,K
def cert(G,K,m0):
    """lower bounds g_n from start m0; returns g (nan after failure), true ratio c_{n+1}/c_n, c"""
    T=len(G); g=np.full(T,np.nan); c=[1.]; lp=np.zeros(T+1)                        # lp = log prod g
    for n in range(m0,T):
        c.append(G[n]*c[-1]+K[n,m0:n]@np.array(c[:-1]))
        v=G[n]+np.minimum(K[n,m0:n],0)@np.exp(-(lp[n]-lp[m0:n]))
        if v<=0: break
        g[n]=v; lp[n+1]=lp[n]+np.log(v)
    while len(c)<T-m0+1: n=m0+len(c)-1; c.append(G[n]*c[-1]+K[n,m0:n]@np.array(c[:-1]))
    return g,np.array(c)
if __name__=='__main__':
    for nm in sys.argv[1:]:
        t0=time.time(); b,E,h,Q,sg,a=build(nm); H=b.H; kap=np.trapezoid(a)/NS; q=np.einsum('ij,ij->i',Q,h)
        ga=[]; 
        for j in range(NS): ga.append(np.log(abs(Q[j+1]@E[j]@h[j]/(Q[j+1]@h[j+1])))/(H/NS))
        ga=np.array(ga); print('%-8s nx %d H %.4f kappa %.4f | q_h %.3f..%.3f | gain g_h mean %.4f (range %.2f..%.2f) 1-kappa %.4f  excess %+.4f'%(os.path.basename(nm),b.nx,H,kap,q.min(),q.max(),ga.mean(),ga.min(),ga.max(),1-kap,ga.mean()-1+kap),'%.0fs'%(time.time()-t0),flush=True)
        for r in (1,5,10,20,30,60,120):
            L=NS//r; T=4*L; G,K=kernel(E,h,Q,sg,r,T); out=[]
            for m0 in range(0,L,max(1,L//8)):
                g,c=cert(G,K,m0); ok=np.isfinite(g[m0:]).all(); c_=c[:3*L+1]; out.append((ok,np.log(g[2*L+m0:3*L+m0]).sum()/H if ok else np.nan,(c>0).all(),np.log(abs(c[3*L]/c[2*L]))/H))
            o=np.array(out,float); neg=np.minimum(K,0); print('   step %.3f H (%.2f): certificate ok %d/%d, rate of the bound %.3f..%.3f | true response positive %d/%d, rate %.4f | mean log G /tau %.3f | share K<0 %.2f'%(r/NS,r/NS*H,o[:,0].sum(),len(o),np.nanmin(o[:,1]) if o[:,0].any() else np.nan,np.nanmax(o[:,1]) if o[:,0].any() else np.nan,o[:,2].sum(),len(o),o[:,3].mean(),np.log(abs(G[:L])).sum()/H,(K[np.tril_indices(T,-1)]<0).mean()),flush=True)
        print('   %.0fs'%(time.time()-t0),flush=True)
