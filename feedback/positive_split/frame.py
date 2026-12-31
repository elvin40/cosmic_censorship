"""Change of variable u=p+lam(t,x) x^-2 int_0^x w p dw. Near-diagonal kernel of the u-equation: k_u=3((1+a)theta^2-a)+(1-a)lam+K lam (K=(x/B)D). lam solves K lam+(1-a)lam=s along ingoing rays,
s=3(a-(1+a)theta^2) (diagonal zero) or its positive part (diagonal>=0). Then the whole kernel of u is computed on a logarithmic grid and its negative part is integrated. Also: the three terms of k at the time of the largest negative part.
usage: frame.py names"""
from budget import *
def cum(F,G,y,dl):                                        # kernel of the product of two Volterra operators, trapezoidal rule in log
    W=y*dl; return np.tril((F*W)@G-.5*(F*np.diag(G)[None]*W[None]+np.diag(F)[:,None]*W[:,None]*G))
def go(nm,N=420,st=5):
    b=mk(nm); x=b.x; o=b.o; l=np.linspace(np.log(.03*b.rc.min()),0,N); y=np.exp(l); dl=l[1]-l[0]; Ey=o.ev(y); w=y*dl; Wt=np.tril(np.ones((N,N)))*w; np.fill_diagonal(Wt,w/2); Wt[:,0]/=2; n=b.n; res={}
    from cone_kernel import kern
    lam={'zero diagonal':np.zeros(len(x)),'positive part':np.zeros(len(x))}; out={k:[] for k in lam}; base=[]; mxl={k:0 for k in lam}; chk={k:0 for k in lam}; pk=(0,)
    for r in range(3*n):
        h=b.c.at(np.array([((r+.5)/n)%1.]))[0]; th,G,B=(f[0] for f in o.fields(h[None])); a=G/B-1; A=(B-x)[:,None]*np.where((B-x>=0)[:,None],o.D,o.DL)-np.diag((1-a)*B*o.xi); A[0]=0; s=3*(a-(1+a)*th**2)*B*o.xi; S={'zero diagonal':s,'positive part':np.maximum(s,0)}; old={k:v.copy() for k,v in lam.items()}
        for k in lam: v=lam[k]; M=np.eye(len(x)); lam[k]=np.linalg.solve(M-b.dt/2*A,v+b.dt/2*(A@v)+b.dt*S[k]); lam[k][0]=0
        if r<2*n or (r%st): continue
        ay,By,ty=Ey@a,Ey@B,Ey@th; hx=Ey@(o.D@h); k3,c1,c2,Qq,_=kern(y,ty,ay,By,y*hx); k3=np.nan_to_num(k3); K=np.tril((By/y**3)[:,None]*k3*y[None]); q=(np.maximum(-K,0)*Wt).sum(1); base.append(q.max())
        if q.max()>pk[0]:
            j=q.argmax(); I=np.r_[0,ct(2*ty*By,l)]; m=(I[:,None]-I[None])/By[:,None]; f=(By/y**3)[j]*y*Wt[j]; t1=c1[j]*f.sum(); t2=c2[j]*(m[j]*f)[:j+1].sum(); pk=(q.max(),r-2*n,y[j]/b.rc[r%n],t1,t2,(K[j]*Wt[j]).sum()-t1-t2,-3*ay[j]*f.sum())
        al=2*ay*By/y-1; T1=np.tril(y[None]/y[:,None]**2); C=np.tril(2*(By/y**3)[:,None]*y[None]-(By*(1+ay))[None]/y[:,None]**2)
        for k in lam:
            L=Ey@((lam[k]+old[k])/2); DL=By/y*(Ey@(S[k]*0)) ; sk=3*(ay-(1+ay)*ty**2); sk=sk if k=='zero diagonal' else np.maximum(sk,0); DL=By/y*(sk-(1-ay)*L)
            M=K+DL[:,None]*T1+L[:,None]*(C+T1*(al[None]-al[:,None])+cum(T1,K,y,dl)); E=np.r_[0,ct(L,l)]; Rk=np.tril((L/y**2)[:,None]*y[None]*np.exp(np.clip(E[None]-E[:,None],-600,600))); Ku=M-cum(M,Rk,y,dl)
            p=np.cos(3*y); u=p+L*((T1*Wt)@p); e=abs((Ku*Wt)@u-(M*Wt)@p)[N//4:].max()/abs((M*Wt)@p)[N//4:].max(); chk[k]=max(chk[k],e)
            out[k].append((np.maximum(-Ku,0)*Wt).sum(1).max()); mxl[k]=max(mxl[k],abs(L).max())
    H=b.H; print('%-6s int over the (half) period of sup_x of the negative part: p %.2f'%(nm,np.mean(base)*H),*['| u, lam %s: %.2f, sup|lam| %.1f'%(k,np.mean(v)*H,mxl[k]) for k,v in out.items()],'| identity check',*['%s %.1e'%q for q in chk.items()])
    if len(pk)>1: print('       largest negative part %.2f at step %d, x=%.2f rho_c. Row integral of the terms there: theta^2-2m/r term %.2f, c2 term %.2f, V_x term %.2f; the 2m/r term alone %.2f'%pk,flush=True)
from scipy.integrate import cumulative_trapezoid as ct
if __name__=='__main__':
    for nm in sys.argv[1:]: go(nm)
