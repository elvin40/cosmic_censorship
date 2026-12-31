"""Gradient of K(V) in h0 (adjoint representation (5.6)): contributions c_j=h0_j dK/dh0_j of 40 hat functions; sum = kappa. Reports the negative share. dn.py."""
import ev_lines as EL,dn,numpy as np
for k in ('control','pair','rand0','rand1','rand3','ker'):
    R,f=EL.L()[k]
    for x in (.05,.8,.95):
        o=[]
        for N in (800,1600):
            v=np.linspace(0,R,N+1);h=f(v+1e-300);h=h*EL.thr(v,h)*x;n=np.linspace(0,R,41);B=[np.interp(v,n,np.eye(41)[j]) for j in range(41)];K=lambda q:dn.run(v,q)[2][-1];e=2e-3*(1-x)
            c=np.array([(K(h*(1+e*b))-K(h*(1-e*b)))/(2*e) for b in B]);kap=(K(h*(1+e))-K(h*(1-e)))/(2*e);o.append((kap,c.sum()/kap,c.min()/kap,c.max()/kap,-c[c<0].sum()/np.abs(c).sum()))
        print(k,x,' | '.join('kap %.4g sum/kap %.4f min %.4f max %.4f neg share %.3f'%q for q in o),flush=True)
