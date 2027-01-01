import sys; from attack import *
for ta in (.25,.5):
    k=int(np.argmin(abs(((ph-b.smin-ta/H+.5)%1)-.5))); f=b.bg(ph[k]); r,e=frame(f,q); P=halfmap(k); u=(lambda y:y/np.linalg.norm(y))((lambda y:y-e*(e@y))(r*f['hx']))
    for m in (25,50,75):
        for cut in (1e-7,1e-5,1e-3):
            Bs=basis(m); pr=lambda Y:Y-np.outer(e,e@Y); Z=pr(r[:,None]*Bs); U,s,Vt=np.linalg.svd(Z,full_matrices=False); kk=s>cut*s[0]; T=Vt[kk].T/s[kk]; S1=pr(r[:,None]*(P@(Bs@T))); U=U[:,kk]; ev=np.sort(abs(np.linalg.eigvals(U.T@S1)))[::-1]; w=W(U,S1,u,.25,np.log(ev[0])); print(nm,N,ta,m,cut,kk.sum(),'W %.2f rate %.3f'%w,'largest singular values off the axis',np.round(np.linalg.svd(S1,compute_uv=False)[:4],2))
