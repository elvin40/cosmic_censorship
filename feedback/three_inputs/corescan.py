"""scan over phase and x0: gain (one LP) on the smallest cone K(x0,c_R,m_R,M_R) containing the eigenvector R. Positive gain is necessary for an invariant cone of this family. prints the best cases, then the full test with loosened constants.
usage: NAME M NE K EPS nphase"""
import sys; A_=sys.argv[:]; sys.argv=A_[:6]+['0','0']; exec(open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/corecone.py').read().split("if __name__")[0]); res=[]; nph=int(A_[6])
X0=(.02,.05,.1,.2,.3,.45,.6,.8); Cum=[np.eye(nx)]
for i in np.linspace(0,n,nph+1).astype(int)[:-1]:
    Q=np.eye(nx)
    for j in range(n): Q=E[(i+j)%n]@Q
    Q=sg*Q/abs(w[0]); wq,vq=np.linalg.eig(Q); r=T@vq[:,abs(wq).argmax()].real
    for x0 in X0:
        cR,mR,MR,e=member(r,x0)
        if not(e>0 and mR>0): continue
        c=(x0,cR*1.02,mR-.01,MR+.03); A,e_,_,_=rows(Pin,c); one=(s.mean@T@Pin); z=linprog(s.mean@T@Q@Pin,A_ub=-A,b_ub=np.zeros(len(A)),A_eq=one[None],b_eq=[1.],bounds=(-1e6,1e6),method='highs'); res.append((z.fun if z.status==0 else -np.inf,i/n,x0,cR,mR,MR,Q))
res.sort(key=lambda q:-q[0]); print('  cones that contain R: %d; with positive gain: %d'%(len(res),sum(q[0]>0 for q in res)))
for g,p,x0,cR,mR,MR,Q in res[:4]:
    print('  best: phase %.3f a_C %.2f x0 %g c_R %.2f m_R %.2f M_R %.2f gain %.4g'%(p,s.a[int(round(p*n))%n],x0,cR,mR,MR,g),end='')
    if g>0:
        for l in ((1.05,.05,.3),(1.1,.1,1.)):
            for kp in (1,2): gg,wm,wl,fb=test(sg*np.linalg.matrix_power(Q,kp),(x0,l[0]*cR,mR-l[1],MR+l[2])); print(' | loosened %s k=%d gain %.3g %s margin %.2g'%(l,kp,gg,'INVARIANT' if fb==0 and wm>0 else 'no',wm),end='')
    print(flush=True)
