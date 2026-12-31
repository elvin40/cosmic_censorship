"""Finite criterion (SIGN_D.md): D zero-free outside |z|=R and log|D|<=L there imply |coefficient of z^-k in log D| R^-k <= 2L for all k. Violation for one k proves a multiplier outside R.
Here R=e^{c0 H}, c0=1.02 max(C_E,(1+<a>)/2,..). L from max |V_z|_HS^2/2 (needs no spectrum) and from max log|D|."""
from core import *
def run(nm,d,Dl,m=20):
    b=make(nm,10.,d); a=b.amean(); H=b.H; c=1.02*max(CE(b)[0],(1+a)/2,1-a if a>1/3 else 0); v=V(b,0.,Dl); z=np.linalg.eigvals(b.map(.8*min(a/(1-a),1),(1.,))[0]); z=z[np.argsort(-abs(z))]; R=np.exp(c*H); out=z[abs(z)>R]
    lD=[];hs=[];kap=[]
    for j in range(m+1):
        A=v.mat(c,np.pi*j/m); k=np.linalg.eigvals(v.square(A)); lD.append(np.log(np.abs(np.prod((1-k)*np.exp(k))))); hs.append((abs(A)**2).sum()/2); kap.append(abs(k).max()); 
        if j==0: s0=np.prod(((1-k)*np.exp(k))).real
    f=np.r_[lD,lD[-2:0:-1]]; F=np.fft.rfft(f)/len(f); Jen=np.log(abs(out)/R).sum()
    q=(out/R); N=len(f); th=2*np.pi*np.arange(N)/N; g=f-sum(np.log(abs(1-x*np.exp(-1j*th))) for x in q) if len(q) else f; e=2*np.real(np.fft.fft(g)/N)[:9]     # Re log E = sum e_k cos k th
    co=[e[k]-(sum(x**k for x in q).real/k if len(q) else 0) for k in range(1,9)]; L1,L2=max(hs),max(lD); f1=[k+1 for k in range(8) if abs(co[k])>2*L1][:1]; f2=[k+1 for k in range(8) if abs(co[k])>2*L2][:1]
    return '%-13s d=%.3f c0=%.3f r1=%.3f outside %d | D(c0)=%.3g | max|V|_HS^2/2=%.1f max log|D|=%.2f | mean log|D| %.3f, sum of (rate-c0)H %.3f | coefficients k=1..6 %s | first k: %s (HS bound) %s (exact max)'%(nm,d,c,np.log(abs(z[0]))/H,len(out),s0,L1,L2,F[0].real,Jen,np.round(co[:6],2),f1,f2)
if __name__=='__main__':
    for d,D in ((.05,.13),(.04,.1)):
        for nm in ('css 0.3333333333','path 0.5','path 0.6','path 0.8','path 1','rough 8','rough 11','css 0.57613','css 0.69688','css 0.76559'): print(run(nm,d,D),flush=True)
