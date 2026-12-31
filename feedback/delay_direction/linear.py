"""Control: linearized flow against full nonlinear differences. (a) p-derivative mode against runs at a+-da, (b) injected bump at two amplitudes."""
from delay import *
f=lambda r,rc: np.exp(-((r/rc-.3)/.06)**2)
Ti=T0+.375*HE; rc=float(B.rc(Ti)); fun=lambda r:np.exp(-((r/rc-.3)/.06)**2); Te=Ti+1.6*HE
L=march(B,B.h0*(1+B.a),B.R0,B.u0,Te,D=np.zeros((B.N,1)),inject=[(Ti,0,fun)],store=50)[1]
for e in (1e-6,5e-7,1e-7):
    hu=lambda s:(lambda o,h,R:o.ev(((o.A@o.geo(h)[1])*(o.D@h)+(o.B@o.geo(h)[1])*o.x*o.geo(h)[0])/(2*R),y/R))(B.o,s[2],s[1])
    X=[march(B,B.h0*(1+B.a),B.R0,B.u0,Te,nl=[(Ti,lambda r,s=s:s*e*fun(r))],store=50)[1] for s in (1,-1)]
    for i in (np.searchsorted([Tof(s) for s in L],Ti+q) for q in (.3,1.5,2.5)):
        o=B.o;y=np.linspace(0,1,300)*float(B.rc(Tof(L[i])))
        g=lambda S:o.ev(S[i][2],y/S[i][1])+(L[i][0]-S[i][0])*hu(S[i]); d=(g(X[0])-g(X[1]))/(2*e); l=o.ev(L[i][3][:,0],y/L[i][1]); second=np.abs(g(X[0])+g(X[1])-2*g(L)).max()/2/np.abs(g(X[0])-g(X[1])).max()*2
        print('eps %.0e T-Tinj %.2f  max|lin| %.3e  relative difference nonlinear-linear %.1e  second-order part %.1e  du %.1e'%(e,Tof(L[i])-Ti,abs(l).max(),abs(d-l).max()/abs(l).max(),second,X[0][i][0]-L[i][0]))
