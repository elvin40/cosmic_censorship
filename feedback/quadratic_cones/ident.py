"""Identities for the axis h_x (norm N, everything modulo V_x, unit axis u):
(a) S_x = K h_x - (B/x^2) theta[(1+a)theta^2-3a];  (b) evolution functional of <h,p>/|h|: d_u = A_uu, d_perp = 2(Au)_perp - S_perp/|h|.  Relative defects.
Then along the largest solution gamma(t): d log gamma/dt, zero of theta in units of rho_c, top of A on the complement. usage: ident.py name a0 a1 g be [delta]"""
from cone import *
nm=sys.argv[1]; q=tuple(float(v) for v in sys.argv[2:6])+(0.,); b=Bg(nm); P,dt=prep(b,'amp',q); n=len(P); D1=[];D2=[]
for i in range(0,n,max(1,n//12)):
    f=b.f(i/n); w,wt,wx=weight(b,f,q); x=b.x[1:]; g=b.Q[1:]; z=w>0; w1=np.where(z,w,1); r=np.where(z,np.sqrt(g*w1),0); B,a,W,th=(f[k][1:] for k in ('B','a','W','th')); j=1.5*a*W-.5+.5*(wt-(B-x)*np.where(z,wx,0)); K=f['K'][1:,1:]*(r[:,None]/np.where(r>0,r,np.inf)); A=(K+K.T)/2+np.diag(j)
    ez=r*f['Vx'][1:]; ez/=np.linalg.norm(ez); pr=lambda v:v-(v@ez)*ez; h=r*f['hx'][1:]; hh=pr(h); nh=np.linalg.norm(hh); u=hh/nh; Sx=(f['K']@f['hx'])[1:]-B/x**2*th*((1+a)*th**2-3*a); Sh=pr(r*Sx); Au=pr(A@u); dpred=2*Au-2*(Au@u)*u-(Sh-(Sh@u)*u)/nh
    La,uu,d,_=P[i]; Lk=La[1:]; du=d@uu; D1.append(abs(du-u@Au)/(abs(du)+1)); D2.append(abs(np.linalg.norm(d-du*uu)-np.linalg.norm(dpred))/np.linalg.norm(dpred))
print(nm,q,'defect of d_u=A_uu: %.1e; of |d_perp|: %.1e'%(max(D1),max(D2)))
dl=float(sys.argv[6]) if len(sys.argv)>6 else 0.; ok,Y,s=solve(P,dt,dl); print('  delta',dl,'closed',ok,'c2 in [%.3f,%.3f] mean s %.3f'%(np.exp(Y.min()),np.exp(Y.max()),s))
for i in range(0,n,n//20):
    f=b.f(i/n); th=f['th'][1:]; k=np.where(th[1:]*th[:-1]<0)[0]; v,sv=M(P[i],np.exp(Y[i])); print('   phase %.2f rho_c %.4f zeros x/rho_c %s x %s | top of A %.2f | log gamma %.2f, M %.2f, s %.2f'%(i/n,f['rc'],np.round(b.x[1:][k]/f['rc'],1),np.round(b.x[1:][k],3),P[i][0][-1],Y[i],v,sv))
