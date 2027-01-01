# near-critical solution: period, past cone C, sign of a and rho, scales R_q, leading mode by differences. usage: ana5.py N
import sys,numpy as np; from crit5 import *
from scipy.optimize import least_squares
from scipy.signal import find_peaks
N=int(sys.argv[1]); lo,hi,rout,uh,lh=np.load(f'st_{N}.npy')
def run(p):
    S=[]; o=evolve(p,N,rout,lambda u,r,h,B,th,g,H,lab:S.append((u,r.copy(),h.copy(),lab.copy()))); return S,o[0]
S0,o0=run(lo); u0=np.array([s[0] for s in S0]); qs=(.05,.1,.15,.3)
def scale(r,g,q):
    K=np.log(g); return np.exp(np.interp(q,K,np.log(r))) if K[-1]>q else np.nan
P=[]
for s in S0:
    B,th,g,H=geom(s[1],s[2]); P.append([(1-H/g).max(),B.min(),B.max(),(rho(B)*g/H-1).min(),*[scale(s[1],g,q) for q in qs]])
P=np.array(P); mu=P[:,0]
# times of the maxima of max_r(1-A): u_k = u* - c exp(-k Delta)
pk,_=find_peaks(mu,prominence=.05); up=u0[pk]; print('maxima of max mu at u=',np.round(up,6),'values',np.round(mu[pk],4))
best=None
for a in range(0,len(up)-4):
    for b in range(a+5,len(up)+1):
        U=up[a:b]; k=np.arange(len(U))
        f=lambda x:(np.log(x[0]-U)-x[1]+k*x[2]) if x[0]>U[-1] else 1e3*np.ones(len(U))
        s=least_squares(f,[U[-1]+(U[-1]-U[-2])*1.67,np.log(U[-1]-U[0]+.01),.47],x_scale=[1e-4,1,.1]); e=np.sqrt(np.mean(s.fun**2))
        if (best is None or (e<.01 and b-a>best[1]) or (e<best[0] and b-a>=best[1])): best=(e,b-a,s.x,a,b)
e,_,x,a,b=best; us_,D=x[0],x[2]; print(f'u*={us_:.9f} Delta={D:.4f} rms {e:.4f} maxima used {a}..{b-1}  (published Delta 0.46717)')
T=-np.log(np.maximum(us_-u0,1e-300)); Ta=-np.log(us_-up[a]); nper=b-a-1; tt=np.linspace(Ta+D,Ta+nper*D,2000)
ii=(u0<us_); I=lambda q:np.interp(tt,T[ii],q[ii])
print('state range used T=%.2f..%.2f'%(tt[0],tt[-1]))
print('over r on all stored cones: min B %.3f max B %.3f max mu %.3f min a %.3f'%(I(P[:,1]).min(),I(P[:,2]).max(),I(mu).max(),I(P[:,3]).min()))
for j,q in enumerate(qs):
    L=I(np.log(P[:,4+j])); d=np.gradient(L,tt); w=25; d=np.convolve(d,np.ones(w)/w,'valid'); z=L+tt
    print(f'q={q}: log R_q+T in [{z.min():.2f},{z.max():.2f}]; d log R_q/dT min {d.min():.2f} max {d.max():.2f}')
# past cone C: the ray that reaches r=0 at u*.  dr/du=-H/2, integrate backward from the end of the window
j1=np.searchsorted(T[ii],tt[-1])
best=None
def along(l):
    R=[]
    for s in S0[:j1]:
        if s[3][0]>l or s[3][-1]<l: continue
        B,th,g,H=geom(s[1],s[2]); f=lambda q:np.interp(l,s[3],q); R.append((s[0],f(s[1]),f(B),f(g),f(H)))
    return np.array(R)
lo_,hi_=S0[j1][3][0],S0[j1][3][-1]        # rays between: those inside C reach the center before u*
for _ in range(60):
    l=(lo_+hi_)/2; s=S0[j1]; r=np.interp(l,s[3],s[1]); yy=r*np.exp(T[j1]); 
    if best is None: pass
    # compare the periodic value one period earlier: y=r/(u*-u) grows for rays outside C
    i0=np.searchsorted(T,T[j1]-D); y0=np.interp(l,S0[i0][3],S0[i0][1])*np.exp(T[i0])
    if yy>y0: hi_=l
    else: lo_=l
l=(lo_+hi_)/2; Q=along(l); t=-np.log(Q[:,1]); an=rho(Q[:,2])*Q[:,3]/Q[:,4]-1; ze=-S2*np.gradient(Q[:,2],t); m_=1-Q[:,4]/Q[:,3]
for k in range(1,4):
    g_=np.linspace(t[-1]-k*D,t[-1]-(k-1)*D,500); i=lambda q:np.interp(g_,t,q)
    print('C, period -%d: kappa=<2a>=%.3f <zeta^2>=%.3f  2a in [%.2f,%.2f] B in [%.3f,%.3f] mu in [%.3f,%.3f]'%(k,i(2*an).mean(),i(ze**2).mean(),i(2*an).min(),i(2*an).max(),i(Q[:,2]).min(),i(Q[:,2]).max(),i(m_).min(),i(m_).max()))
# response of log g at the base radius r_q: -d log R_q = d(log g)(r_q)/(2 (r B_r)^2), so only the sign of d(log g)(r_q) matters
for dp in(1e-8,-1e-8,1e-9):
    S1,o1=run(lo*(1+dp)); u1=np.array([s[0] for s in S1]); out=[]
    for T_ in np.arange(Ta,tt[-1],.01):
        u=us_-np.exp(-T_)
        if u>u1[-3] or u>u0[-3]: break
        x=np.exp(-T_)*np.linspace(.03,.8,60); R=[np.exp(np.interp(T_,T[ii],np.log(P[ii,4+j]))) for j in range(4)]
        def state(S,us):
            i=max(np.searchsorted(us,u)-2,0); z=[]
            for s in S[i:i+4]:
                B,th,g,H=geom(s[1],s[2]); z.append(np.r_[np.interp(x,s[1],s[2]),np.interp(R,s[1],np.log(g))])
            w=[np.prod([(u-us[i+m])/(us[i+k]-us[i+m]) for m in range(4) if m!=k]) for k in range(4)]
            return sum(a*b for a,b in zip(w,z))
        d=state(S1,u1)-state(S0,u0); out.append([T_,np.abs(d[:60]).max(),*d[60:]])
    O=np.array(out); n=O[:,1]; m=(n>1e-5)&(n<1e-2); Tm=O[m][:,0]
    print('dp',dp,'outcome',o1,'T in [%.2f,%.2f] = %.1f periods'%(Tm[0],Tm[-1],(Tm[-1]-Tm[0])/D),'growth rate of sup|dh|: %.2f'%np.polyfit(Tm,np.log(n[m]),1)[0],'| '+'; '.join('q=%g: d log g(r_q)/|dh| in [%.3f,%.3f]'%(q,v.min(),v.max()) for q,v in((q,O[m][:,2+j]/n[m]*np.sign(dp)) for j,q in enumerate(qs))))
