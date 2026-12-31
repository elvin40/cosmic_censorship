"""Is the weight or the axis selected? Random weights with the amplitude axis; axes at a fixed angle from the amplitude; the control; no-quotient control. A case counts if some c works."""
from rs import *
from scipy.interpolate import CubicSpline
rs=np.random.default_rng(1); CS=np.arange(.2,.96,.05); TS=np.geomspace(1,20000,40); DEG=20
cases={}
for k2 in KS[:7]: o,h,L,_=css(k2,64); cases['n%.4f'%k2]=(o,sl.expm(L*HE),h,h)
B,S=bgrun(TAGS[0],128,Tend=7.8)
for T in (4.0,4.35,4.7,5.05,5.2,5.4): K=kit(B,S,T,64); cases['T%.2f'%T]=(K['o'],K['P'],K['h'],-state(B,S,K['T']+HE,64)[1])
nm=list(cases); ok=lambda q,w,**k:max(r[0] for r in cone(*setup(*q,DEG,w,**k)[:3],CS,TS))>0
def line(lab,ws):
    R=np.array([[ok(cases[n],w) for n in nm] for w in ws]); th=[i for i,n in enumerate(nm) if n[0]=='T']; ss=[1,2,3,4]
    print('%-46s'%lab,dict(zip(nm,np.round(R.mean(0),2).tolist())),'| all of n=1..4: %.2f, all phases: %.2f, both: %.2f'%(R[:,ss].all(1).mean(),R[:,th].all(1).mean(),R[:,ss+th].all(1).mean()),flush=True)
def bump(sd,k=5): return np.exp(CubicSpline(np.linspace(0,1,k),sd*rs.normal(size=k))(YQ))
xi=-np.log1p(-YQ)
line('author weight',[W])
for p in ((0,0),(1,0),(0,1),(1,1),(2,1),(2,.5),(2,2),(3,1),(1,.5)): line('x^%g (1-x)^%g'%p,[YQ**p[0]*(1-YQ)**p[1]])
line('(1-x)(1-e^-xi)^2',[(1-YQ)*(1-np.exp(-xi))**2]); line('(1-x) xi^2/(1+xi^2)',[(1-YQ)*xi**2/(1+xi**2)])
for sd in (.3,.7,1.5): line('author weight x exp(spline, sd %.1f), 40'%sd,[W*bump(sd) for _ in range(40)])
line('x^p(1-x)^q, p in [0,4], q in [0,2], 60',[YQ**rs.uniform(0,4)*(1-YQ)**rs.uniform(0,2) for _ in range(60)])
print('axis at a fixed angle from the amplitude (author norm, 30 random directions, polynomials of degree 8 with decay)')
x=Ops(64).x
for ang in (10,20,30,45,60):
    r={}
    for n in nm:
        q=cases[n]; o=q[0]; Sf=factor(o,W); u=hu_(o,q[2]); a=rm(Sf,u,q[2][:,None])[:,0]; na=np.linalg.norm(a); c=0
        for _ in range(30):
            v=np.polynomial.chebyshev.chebval(2*o.x-1,rs.normal(size=9)*np.exp(-.35*np.arange(9))); b=rm(Sf,u,v[:,None])[:,0]; v=v-q[2]*(a@b)/na**2; b=rm(Sf,u,v[:,None])[:,0]; ax=np.cos(np.radians(ang))*q[2]/na+np.sin(np.radians(ang))*v/np.linalg.norm(b); c+=ok(q,W,a0=ax,a1=ax)
        r[n]=round(c/30,2)
    print('  %d deg'%ang,r,flush=True)
print('exact growing mode or left vector as axis, and angles (author norm): amplitude-mode, amplitude-left vector')
for n in nm:
    q=cases[n]; o=q[0]; a,l,Y,X,e=setup(*q,DEG); A=X.T@Y; w,R=np.linalg.eig(A); wl,Lf=np.linalg.eig(A.T); i,j=np.argmax(abs(w)),np.argmax(abs(wl)); an=lambda v:np.degrees(np.arccos(min(1,abs(a@np.real(v))/np.linalg.norm(np.real(v))))); f=lambda v:(lambda z:max(r[0] for r in cone(z,z@A,Y,CS,TS)))(np.real(v)/np.linalg.norm(np.real(v)))
    print('  ',n,'multipliers',np.round(w[np.argsort(-abs(w))][:3],2),'angles %.0f %.0f'%(an(R[:,i]),an(Lf[:,j])),'best margin with axis: amplitude %+.3f, mode %+.3f, left vector %+.3f'%(max(r[0] for r in cone(a,l,Y,CS,TS)),f(R[:,i]),f(Lf[:,j])),flush=True)
q=cases[nm[0]]; print('control without quotient: fraction of 60 random weights with a cone',np.mean([ok(q,YQ**rs.uniform(0,4)*(1-YQ)**rs.uniform(0,2),quot=False) for _ in range(60)]),'author weight',text(cone(*setup(*q,DEG,quot=False)[:3],CS,TS)))
