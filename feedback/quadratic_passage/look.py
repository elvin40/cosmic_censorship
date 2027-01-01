"""Optimal weight against the prediction of the limit operator: slope of log w in log x on the plateau, 3-2 sqrt(3/g), g=dlog rho_c/dt; and kappa(t). Also cos^2 between h_x, the left functional beta, and the leading right mode v in this weight, over time.
usage: look.py name nt ne k eps"""
from opt import *
nm=sys.argv[1]; o=Opt(nm,int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5])); v=np.load(D+'/logs/opt_%s.npy'%nm); b=o.b; n=o.n
S=[expm(b.dt*b.Lp(b.f((i+.5)/n))) for i in range(n)]; p=b.f(0)['hx'].copy(); Pv=[None]*n
for r in range(4):
    for i in range(n): Pv[i]=p.copy(); p=S[i]@p; p/=np.linalg.norm(p)
zz=np.array([zero(b,o.F[i])/o.F[i]['rc'] for i in range(n)]); R=[]
for i in range(n):
    ka,y,A,r,E,Gi=o.slice(v,i,1.,False); f=o.F[i]; X=o.X[i]; ph,mp,cC=o.phi(v,i); e=r*f['Vx'][1:]; e/=np.linalg.norm(e); un=lambda c:(lambda q:q/np.linalg.norm(q))(c-(c@e)*e); u=un(r*f['hx'][1:]); l=un(o.Be[i]/r); w=un(r*Pv[i][1:]); s=np.log(X); m=(X>3)&(X<.5/f['rc'])
    sl=np.polyfit(s[m],ph[m],1)[0] if m.sum()>6 else np.nan; g=f['rcd']/f['rc']; R.append((i/n,f['rc'],zz[i],g,sl,3-2*np.sqrt(3/g) if g>.05 else np.nan,ka,(u@l)**2,(u@w)**2,(l@w)**2))
R=np.array(R); print(nm,'columns: phase, rho_c, zero/rho_c, g, slope of log w (3rho_c<x<.5), 3-2sqrt(3/g), kappa, cos2(h,l), cos2(h,v), cos2(l,v)'); 
for q in R[::max(1,n//26)]: print(' '.join('%7.3f'%x for x in q))
print('min over time: cos2(h,l) %.3f cos2(h,v) %.3f cos2(l,v) %.3f; max kappa %.2f'%(*R[:,7:].min(0),R[:,6].max()))
