"""At the time tau=0.5 after the minimum of rho_c, c2=0.25: narrowing of the cone (largest gamma' with Q_gamma'(Sp)>=mu Q_gamma(p)); other weights; other axes; random axes. usage: generic.py name m"""
from fixed import *; from chain import nxt
nm,m=sys.argv[1],int(sys.argv[2]); b=Bg(nm); Bs=splines(b,m); n=b.n; i0=int(np.argmin(b.rc[:n])); i=int(round(i0+.5/b.H*n))%n; g3=np.sqrt(3)/6; S=np.eye(b.N)
for k in range(i,i+n): A1,A2=(b.Lp(b.f(((k%n)+.5+c)/n)) for c in (-g3,g3)); S=expm(b.dt/2*(A1+A2)+np.sqrt(3)/12*b.dt**2*(A2@A1-A1@A2))@S
f=b.f(i/n); X=b.x/f['rc']; lm=np.linspace(0,2*3.4*b.H+.5,200); gs=np.exp(np.linspace(-6,-.1,25))
q=(2,-2,1,1,0.); r,Q0,S1,Sg,ax=setup(b,S,Bs,f,q); u=ax(f['hx']); s2,U=np.linalg.eigh(Sg); v,l=nxt(np.maximum(s2,1e-300),U.T@(S1.T@u),U.T@(Q0.T@u),.25); print(nm,'H %.2f image cone: c2 0.25 -> %.3f (angle about the axis %.0f -> %.0f degrees), rate %.2f'%(b.H,np.exp(v),np.degrees(np.arccos(.5)),np.degrees(np.arccos(min(1,np.exp(v/2)))),l/2/b.H))
o=[]
for a0 in (1,2,3):
    for a1 in (1,0,-1,-2,-3):
        for be in (0,1): q1=(a0,a1,1,be,0.); r1,Q1,S2,Sg1,ax1=setup(b,S,Bs,f,q1); u1=ax1(f['hx']); o.append((q1[:2]+(be,),width(None,Sg1,S2.T@u1,Q1.T@u1,[.25],lm)[0]))
print('  weights (a0,a1,be) with W>0 at c2=.25: %d of %d; failing:'%(sum(w>=0 for _,w in o),len(o)),[p for p,w in o if w<0])
C={'theta_x':b.o.D@f['th'],'1':np.ones(b.N),'1/(1+X)':1/(1+X),'1/(1+X)^2':1/(1+X)**2,'1/(1+X)^3':1/(1+X)**3,'X/(1+X)^3':X/(1+X)**3}; rg=np.random.default_rng(1); s=np.arcsinh(X)
R=[]
for k,c in C.items(): v=ax(c); w=width(None,Sg,S1.T@v,Q0.T@v,gs,lm)[0]; w2=width(None,Sg,S1.T@v,Q0.T@v,[.25],lm)[0]; print('  axis %-10s cos with h_x %.2f  W at c2=.25 %5.2f  best c2 %5.2f'%(k,abs(v@u),w2,w))
for k in range(200): c=np.cos(np.outer(s/s[-1],np.arange(8))*np.pi)@rg.normal(size=8)/(1+X); v=ax(c); R.append((abs(v@u),width(None,Sg,S1.T@v,Q0.T@v,gs[::3],lm[::3])[0]))
R=np.array(R); print('  200 random axes: share with W>0 for some c2 %.2f; by |cos| with h_x:'%(R[:,1]>=0).mean(),' '.join('%.1f-%.1f: %.2f (%d)'%(a,a+.2,(R[(R[:,0]>=a)&(R[:,0]<a+.2),1]>=0).mean() if ((R[:,0]>=a)&(R[:,0]<a+.2)).any() else np.nan,((R[:,0]>=a)&(R[:,0]<a+.2)).sum()) for a in (0,.2,.4,.6,.8)),flush=True)
