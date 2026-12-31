"""Solution 1 in the format of cone_long_period/st, two grids: start from the stored element state s1el (no_mode/lib.py), Newton iteration in double-double (cone_long_period/ddsolve.py, used read-only). Resumes."""
import os,sys; D=os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode=True; sys.path[:0]=[D+'/../cone_long_period']; from ddsolve import *; from scipy.interpolate import make_interp_spline as mis
for out,(ne,k,eps,N,q),src in (('s1A',(10,12,.05,50,6),None),('s1B',(13,14,.04,70,6),'s1A')):
    f=D+'/st/'+out
    if os.path.exists(f+'.npz') and bool(np.load(f+'.npz')['ok']): n=Sol(ne,k,eps,N,q,np.load(f+'.npz')['sb']); _,h,H=load(f); report(out,n,h,H); continue
    if src is None:
        sys.path[:0]=[D+'/../no_mode',D+'/../return_map']; import lib; d=lib.load('s1el',400,(13,9)); q0=d['s']; ev=q0.ev if hasattr(q0,'ev') else q0.o.ev; t=np.asarray(d['ts'])/d['H']; hs=np.asarray(d['hs']); hs=hs[:-1] if t[-1]>1-1e-9 else hs; t=t[:len(hs)]; F=mis(np.r_[t-1,t,t+1,t+2],np.vstack([-hs,hs,-hs,hs]),k=7,axis=0); n=DDSol(ne,k,eps,N,q); h=(F(n.sig())@ev(np.minimum(n.x,1.)).T).reshape(N,q+1,n.nx); H=float(d['H'])
    else: s0,h0,H=load(D+'/st/'+src); n=DDSol(ne,k,eps,N,q,mesh(s0,h0,N)); h=s0.interp_to(h0,n)
    h,H,ok=n.newton(np.stack([h,0*h],-1),[H,0.],out=f,it=25); print('converged',ok); report(out,n,h[...,0],H[0])
