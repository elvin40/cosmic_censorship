from cone1 import *
C2=dict(C);C2['P2']=[(lambda d:1/d**2,'P','P')]
for n,r in ((26,1.8),(34,2.2)):
    e=grid(n,r)*r**2;X=cone(e,C2);l=np.diff(e);k=(e[1:]**2-e[:-1]**2)/2;Ee=np.outer(np.diag(l).ravel(),np.diag(l).ravel())
    c,g=minim(X['PS1']+X['PJB'],l,8);print(n,r,'R1/E^2 min %.4f'%c)
    c,g=minim(X['PS1']+X['PJB']+X['P2'],l,8);print('  R1+R2 /E^2 min %.4f'%c)
    for mu in (.25,.5,.75,1,1.25,1.5,1.75):
        tot=X['PS0']+(1-mu)*X['EbEb']+X['G']+X['PS1']+X['PJB']+mu*Ee+X['P2']
        c,g=minim(tot,l+l*e[1:]**.5,10);print('  mu',mu,'full min over (int(1+s^.5)g2)^2 %.4f'%c,np.round(g*np.sqrt(l),2).tolist() if c<0 else '',flush=True)
