"""Bondi evolution of the spherical Einstein-scalar system, Lambda=1 (r_0=1): h_u=(gt/2)h_r+((1-L r^2)g-gt)(h-hb)/(2r). Illustration only."""
import numpy as np, sys
def run(A,c,s,N,umax=30,L=1.0,rmax=1.85):
    r=np.linspace(0,rmax,N+1); dr=r[1]; phi=A*np.exp(-((r-c)/s)**2); h=phi+r*np.gradient(phi,dr,edge_order=2)   # hb=phi
    def aux(h):
        I=np.concatenate([[0],np.cumsum((h[1:]+h[:-1])/2)*dr]); hb=np.where(r>0,I/np.where(r>0,r,1),h[0])
        q=np.where(r>0,(h-hb)**2/np.where(r>0,r,1),0); lg=np.concatenate([[0],np.cumsum((q[1:]+q[:-1])/2)*dr])
        g=np.exp(lg); F=(1-L*r**2)*g; J=np.concatenate([[0],np.cumsum((F[1:]+F[:-1])/2)*dr]); gt=np.where(r>0,J/np.where(r>0,r,1),g[0]); return hb,g,gt
    def rhs(h):
        hb,g,gt=aux(h); a=gt/2; hr=np.empty_like(h)
        fw=np.empty_like(h); fw[:-2]=(-3*h[:-2]+4*h[1:-1]-h[2:])/(2*dr); fw[-2]=(h[-1]-h[-2])/dr; fw[-1]=fw[-2]
        bw=np.empty_like(h); bw[2:]=(3*h[2:]-4*h[1:-1]+h[:-2])/(2*dr); bw[:2]=fw[:2]
        hr=np.where(a>0,fw,bw); S=np.where(r>0,((1-L*r**2)*g-gt)*(h-hb)/(2*np.where(r>0,r,1)),0); return a*hr+S,hb,g,gt
    i0=int(round(1/dr)); u=0; t=0; nxt=0; out=[]
    while u<umax:
        k1,hb,g,gt=rhs(h); one=gt/g; w=r/2*(1-L*r**2/3-one)
        if t>=nxt: 
            j=np.argmin(np.where((r>0.05),one,9)[:i0]); out.append((t,u,w[i0],w[int(1.3*i0)],abs((h-hb)[i0]/r[i0]),abs((h-hb)[int(1.3*i0)]/1.3),one[:i0][r[:i0]>.05].min(),r[j])); nxt+=1
        if one[1:i0].min()<2*dr or t>40: break
        du=0.4*dr/np.abs(gt/2).max(); k2=rhs(h+du/2*k1)[0]; h=h+du*k2; u+=du; t+=du*g[i0]   # t: time normalised at r=1
    return out
for A,N in ((0.45,4000),(0.45,8000),(0.7,8000)):
    print('A',A,'N',N,' columns: t, u, mass(r=1), mass(r=1.3), |xi|(1), |xi|(1.3), min(1-mu) for r<1, its radius')
    for o in run(A,0.55,0.12,N): print(' '.join('%.5g'%q for q in o))
