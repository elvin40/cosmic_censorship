from base import *
yy=np.array([0,.05,.1,.2,.3,.4,.5,.6,.7,.8,.9,.95,1.])
for tag in TAGS:
    B,S=bgrun(tag,128,Tend=7.5)
    for T in np.arange(4.0,5.75,.15):
        for M in ((64,96) if tag==TAGS[0] and abs(T-4.3)<.01 else (64,)):
            K=kit(B,S,T,M); o=K['o']; pu=K['pu']; nz=int((pu[:-1]*pu[1:]<0).sum())
            w,X=lead(K['P']); r=(K['W']@X[:,0]).real; r/=r[-1]
            print(tag[4:],M,'T %.3f zeros of phi_u on slice %d'%(K['T'],nz),'P:',np.round(w[:7],3)); 
            if nz==0:
                wq,_=lead(K['Ph']); print('   quotient:',np.round(wq[:6],3))
                wl,L=lead(K['Ph'].T); 
                q=np.array([o.x**0]);  # quadrature density of left vector: e*(w)=int l(x) w dx, l from weights
                cw=np.linalg.solve(o.ev(np.eye(M),o.x).T,(o.J[-1])); l=(L[:,0].real/cw); l=o.ev(l,yy); l/=l[abs(l).argmax()]
                print('   left density',np.round(l,3))
            print('   w mode  ',np.round(o.ev(r,yy),3)); print('   phi_u   ',np.round(o.ev(pu,yy),3),flush=True)
