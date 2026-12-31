"""Responses along the leading mode in the frame of central proper time (fixed u, fixed r, fixed u_*), and the scale functionals R_q = radius at which A(x)=int_0^x a dy/y = log(ds of redshift) equals q.
Frame change: psi^u = psi + beta V, V=h_t+x h_x, beta(t) = int_{-inf}^t (u_s/u_t) b(s) ds, u_t = 2e^{-t}/gbar_C, b=int_0^1 (1+a)m dy/y (response of log gbar_C). E_tr is a positive multiple of V.
D log R_q(v) = -dA(x_q)/a(x_q). Printed: dR(v) one sign? ; d log R_q/dT along the solution (breathing: >0 somewhere).
usage: order.py name ..."""
import os,sys; sys.dont_write_bytecode=True; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D]
import numpy as np
def load(nm):
    if nm.startswith('s1:'):
        import modes; r=modes.comp(nm); r['mu']=r['w'][0].real; r['Bg']=None
    else:
        import lead; r=lead.comp(nm)
    return r
def ana(r):
    h,d,A,x,ts,H=r['hs'],r['d'],r['A'],r['x'],r['ts'],float(r['H']); n=len(ts)-1; xi=np.r_[0,1/x[1:]]; th=h-h@A.T; lg=((th*th*xi)@A.T)*x; g=np.exp(lg); gb=g@A.T; a=g/gb-1
    C=(r['A'][-1]); gC=gb[:,-1]; G=g/gC[:,None]; B=gb/gC[:,None]; tau=d-d@A.T; Q=((2*th*tau*xi)@A.T)*x; m=Q-((g*Q)@A.T)/gb
    ht=(B-x)*(h@r['Dx'].T)+(G-B)*th*xi; V=ht+x*(h@r['Dx'].T); tV=V-V@A.T; Q=((2*th*tV*xi)@A.T)*x; mV=Q-((g*Q)@A.T)/gb
    ka=((B*th*xi)@A.T)*x/np.where(B>0,B,1)                     # kappa=-zeta
    L=((a*xi)@A.T)*x; I=lambda f:(((1+a)*f*xi)@A.T)*x; dA,dV=I(m),I(mV); b=dA[:,-1]
    s=np.sign(np.trapezoid(m[:,-1],ts)); d,m,dA,b=s*d,s*m,s*dA,s*b
    gr=r['g']; u=2*np.exp(-ts)/gC; per=float(r['sg0'])*np.sign(float(r['mu'])); y=u*b*gr; J=np.r_[0,np.cumsum((y[1:]+y[:-1])/2*np.diff(ts))]
    # beta g u at t: b0+J ; condition at H: value(H)=rho*value(0)*u-scale: u(H)=e^{-H}u(0)
    rho=gr[-1]; uH=u[-1]/u[0]; b0=J[-1]/(rho*uH-1); bt=(b0+J)/(u*gr); err=abs(bt[-1]/bt[0]-1)
    cV=(dV-np.array([np.zeros(len(x))]*(n+1)))
    return dict(x=x,ts=ts,H=H,n=n,a=a,th=th,ka=ka,f=(th**2-ka**2),B=B,L=L,m=m,mV=mV,dA=dA,dV=dV,beta=bt,mu=m+bt[:,None]*mV,dAu=dA+bt[:,None]*dV,per=per,err=err,b=b,u=u)
if __name__=='__main__':
    for nm in sys.argv[1:]:
        o=ana(load(nm)); x,a,L=o['x'],o['a'],o['L']; n=o['n']; k=range(n+1); xx=x[1:]
        chk=abs(o['mV'][:,1:]-o['B'][:,1:]/xx*o['f'][:,1:]).max()/abs(o['mV']).max()
        nrm=lambda z:abs(z).max(1)
        qC=o['mu'][:,-1]; fC=o['f'][:,-1]
        print('%-9s beta in [%.3f,%.3f] (period defect %.0e, sign product %+d), check m[V]=(B/x)f: %.0e | f on C in [%.3f,%.3f] | response at C, central frame: [%.4f,%.4f]; fixed label: [%.4f,%.4f]'%(nm,o['beta'].min(),o['beta'].max(),o['err'],o['per'],chk,fC.min(),fC.max(),qC.min(),qC.max(),o['m'][:,-1].min(),o['m'][:,-1].max()))
        qm=.98*L[:,-1].min(); qs=np.linspace(.02,1,50)*qm; T=[]
        for q in qs:
            w=[]
            for i in k:
                ip=lambda f:np.interp(q,L[i],f[i]); w.append((ip(o['dAu'])/ip(a),ip(o['dV'])/ip(a),ip(o['dA'])/ip(a),np.interp(q,L[i],x),ip(o['mu'])))
            T.append(np.array(w))
        T=np.array(T); lo=T[:,:,0].min(1)/T[:,:,0].max(1); ok=lo>0; br=T[:,:,1].min(1)
        rg=lambda M:'none' if not M.any() else '%.3f..%.3f (%d of 50)'%(qs[M].min(),qs[M].max(),M.sum())
        j=lo.argmax(); print('          -DlogR_q(v)>0 at all phases for q in %s; best q %.3f (x in [%.3f,%.3f]): min %.4f max %.4f | same at fixed label: %s | R_q breathes (dlogR_q/dT>0 at some time) for q in %s; both: %s | tested q %.3f..%.3f'%(rg(ok),qs[j],T[j,:,3].min(),T[j,:,3].max(),T[j,:,0].min(),T[j,:,0].max(),rg(T[:,:,2].min(1)>0),rg(br<0),rg(ok&(br<0)),qs[0],qs[-1]),flush=True)
