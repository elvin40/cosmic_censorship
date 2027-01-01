"""Task 3, lost row of the spline code: modules of ../plateau_asymptotics (read only), cone test by fast.py. For each state and number of splines: conversion of the exit cone (0.4) into the first formula cone (axis L0); cycle from 0.40; the same for the axis smoothed on 60 splines; noise of the axis and of V_x.
EXC: additional splines near C as in chain.py; comparison of one step of the author's propagator with the finite-difference flow on these data. usage: spline.py state fdstate N"""
import os,sys; sys.dont_write_bytecode=True; A=sys.argv[:]; sys.argv=[A[0]]; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../plateau_asymptotics',D]
from pa_forms import *; import chain as ch, quad, fast; from moving import Aof; from scipy.interpolate import BSpline
nm=A[1]; Lc=Loc(); h=Hp(nm,K); F=Forms(h,Lc); s=F.s; b=h.b; R=h.R; ka=s.k0+int(np.searchsorted(s.S,.8)); ke=int(np.argmin(abs(h.tau+2))); ks=list(range(ka,ke,2)); ks=ks+[ke] if ke-ks[-1]>=1 else ks
fr={k:Fw(b,h.F[k],ch.fw(b,h.F[k],F.at(k),0)) for k in ks}; Fx0=Fr(R,0,(2.,-2.,1.),f=h.F[0])
def prod(a,c):
    S=np.eye(b.N)
    for k in range(a,c): S=h.S[k]@S
    return S
def axis(k,sm_):
    G=fr[k]; d=F.at(k)['L2']; d=dens(b,h.F[k],b.Q*d) if sm_ else d; return un(G.pr(np.where(G.r>0,b.Q*d/np.where(G.r>0,G.r,1),0)))
def near(k,ex,ne=24): u=-np.log(1-b.x+ex); u=(u-u[0])/(u[-1]-u[0]); t=np.r_[[0]*3,np.linspace(0,1,ne-2),[1]*3]; return np.nan_to_num(BSpline(t,np.eye(ne),3)(np.minimum(u,1-1e-13)))[:,ne//4:]
def coord(G,B): Z=G.pr(G.r[:,None]*B); U,q,Vt=np.linalg.svd(Z,full_matrices=False); j=q>1e-7*q[0]; return U[:,j],B@(Vt[j].T/q[j])
def test(a,G1,S,u,u1,g,B): q,T=coord(a,B); M=G1.pr(G1.r[:,None]*(S@T)); return fast.maxexit(M,q.T@u,u1,g)
St=prod(0,ka); Sp=prod(ke,K); seg=[prod(a,c) for a,c in zip(ks[:-1],ks[1:])]
for lab,bas in [('%d splines'%m,(lambda k,m=m:splines(b,m,2*h.F[k]['rc']))) for m in (50,70,90)]+[('50 splines + near C %g'%e,(lambda k,e=e:np.hstack([splines(b,50,2*h.F[k]['rc']),near(k,e)]))) for e in (.01,.002)]:
    for sm_ in (0,1):
        U={k:axis(k,sm_) for k in ks}; c=test(Fx0,fr[ka],St,Fx0.u,U[ka],.4,bas(0)); y=.4; G=[y]
        for i,(a,d) in enumerate(zip(ks[:-1],ks[1:])): y=test(fr[a],fr[d],seg[i],U[a],U[d],y,bas(a)) if y>1e-4 else 0.; G.append(y)
        z=test(fr[ke],fr[ka],St@Sp,U[ke],U[ka],y,bas(ke)) if y>1e-4 else 0.
        print('%s N %d %-28s axis L0 %-8s: exit cone -> first formula cone %.3f | cycle 0.40 -> %.3f (min %.3f) -> %.3f | %s'%(nm,b.N,lab,'smoothed' if sm_ else 'nodal',c,y,min(G),z,' '.join('%.2f'%q for q in G[::5])),flush=True)
k=ka; G=fr[k]; print('sin between nodal and smoothed axis at the first node: %.3f'%np.sqrt(max(0,1-(axis(k,0)@axis(k,1))**2)))
# steps on data near C: author's propagator against finite differences and against the local law p_t(1)=(2a_C-1)p(1)+O(width)
sys.path[:0]=[D+'/../review_quadratic_chain',D+'/../review_quadratic_cones']; import lib
H2=lib.get(A[2],int(A[3]))
for e in (.1,.01,.002):
    u=lambda x:-np.log(1-x+e); u0,u1=u(0.),u(1.); t=np.r_[[0]*3,np.linspace(0,1,22),[1]*3]; E=lambda x:np.nan_to_num(BSpline(t,np.eye(24),3)(np.minimum((u(x)-u0)/(u1-u0),1-1e-13)))[:,6:]
    for i in (0,4,8,12):
        a,d=ks[i],ks[i+1]; t0,t1=[h.tau[k]/H2.H+H2.tf/H2.H for k in (a,d)]; Pfd=H2.seg(t0,t1)[0]; f0,f1=H2.bg(t0),H2.bg(t1); p=seg[i]@E(b.x); q=Pfd@E(f0['x']); qi=np.array([np.interp(b.x,f1['x'],q[:,j]) for j in range(q.shape[1])]).T; G=fr[d]; nn=lambda z:np.linalg.norm(G.pr(G.r[:,None]*z),axis=0); er=nn(p-qi)/nn(qi); aC=np.mean([h.F[k]['a'][-1] for k in range(a,d+1)]); law=np.exp((2*aC-1)*(h.tau[d]-h.tau[a])); print('data near C, width %g, tau %.2f: relative difference of the propagators over one step: median %.1e largest %.1e | norm of the image, author/finite differences: %s | value at C of the last spline: author %.4f, finite differences %.4f, local law %.4f'%(e,h.tau[a],np.median(er),er.max(),np.round((nn(p)/nn(qi))[-4:],3),p[-1,-1],q[-1,-1],law),flush=True)
