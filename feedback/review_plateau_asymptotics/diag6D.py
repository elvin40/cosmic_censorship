import sys; A=sys.argv[:]; sys.argv=['x',A[1]]; src=open('spline.py').read(); i=src.index("for lab,bas in"); exec(src[:i])
k=ks[0]; f=h.F[k]; G=fr[k]; o=F.at(k); X=b.x/f['rc']; u=axis(k,0); j=np.argsort(-abs(u))[:5]; print(nm,'first node tau %.2f: largest axis entries at X='%h.tau[k],np.round(X[j],3),np.round(u[j],3)); print(' L2 at X=.01,.1,1,10,100:',[float('%.3g'%np.interp(q,X,o['L2'])) for q in (.01,.1,1,10,100)],'R1',[float('%.3g'%np.interp(q,X,o['R1'])) for q in (.01,.1,1,10,100)],'w',[float('%.3g'%np.interp(q,X,G.w)) for q in (.01,.1,1,10,100)])
print(' sizes: g %.4f Lam %.4f delta %.3f kappa %.3f gL %.4f'%(o['g'],o['Lam'],o['delta'],o['kp'],F.gL[o['i']]),'slow g',np.round(F.s.g[::12],3),'gp*H',np.round(F.s.gp[::12]*b.H,2))
print(' last nodes: 1-x',b.x[-2:]-1,'weight',G.w[-2:],'r',G.r[-2:])
def fixed(k):
    G=fr[k]; d=b.Q*F.at(k)['L2']; q=np.where(G.r>1e-6*G.r.max(),d/np.where(G.r>0,G.r,1),0); return un(G.pr(q))
for lab,ax in (('as in the report',lambda k:axis(k,0)),('entry at the node x=1 set to 0',fixed)):
    U={k:ax(k) for k in ks}; bas=lambda k:splines(b,70,2*h.F[k]['rc']); y=.4; G_=[y]; c=test(Fx0,fr[ka],St,Fx0.u,U[ka],.4,bas(0))
    for j,(a,d) in enumerate(zip(ks[:-1],ks[1:])): y=test(fr[a],fr[d],seg[j],U[a],U[d],y,bas(a)) if y>1e-4 else 0.; G_.append(y)
    z=test(fr[ke],fr[ka],St@Sp,U[ke],U[ka],y,bas(ke)) if y>1e-4 else 0.; print('%s axis %s: exit cone -> first formula cone %.3f | cycle 0.40 -> %.3f (min %.3f) -> %.3f'%(nm,lab,c,y,min(G_),z),flush=True)
