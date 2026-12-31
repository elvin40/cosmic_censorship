"""decay of time harmonics of the third solution on DN lines w=const, for time coordinates sigma=(1-al)*t+al*tau"""
from dn import *; import sys
np.seterr(all='ignore'); np.set_printoptions(precision=1,linewidth=200)
u=np.load(sys.argv[1])['u']; K=(len(u)-1)//2; nt=256; s=DN(K,nt,ymatch=.3,oC=12); c,H=u[:-1],np.exp(u[-1]); w1,w2=s.lines(c,H); L=s.march(c[:,None],np.array([H]),[w2],keep=True); q=s.cone(L[-1][1][...,0],H); W=np.array([l[0] for l in L])
lx=np.log(q['XC'])/H; print('a',q['am'],'a max',q['a'].max(),'dt/dtau',q['dt'].min(),q['dt'].max())
n=512; sg=np.arange(n)/n; e2=lambda f,t:np.real(np.exp(2j*np.pi*np.outer(t,s.k))@np.fft.fft(f)/nt); eo=lambda f,t:np.real(np.exp(1j*np.pi*np.outer(t,2*s.k+1))@np.fft.fft(f*np.exp(-1j*np.pi*s.tau))/nt)
for al in (0,.5,1.,1.5):
    tau=sg.copy()
    for _ in range(4000): tau+=.3*(sg-(tau-(1-al)*e2(lx,tau)))
    if abs(sg-(tau-(1-al)*e2(lx,tau))).max()>1e-8: print(al,'map failed'); continue
    for w in (.05,2,5,8,11,14,18,25,40):
        Y=L[np.argmin(abs(W-w))][1][...,0]; h=eo(Y[1],tau); G=e2(np.log(Y[3]/q['bC']),tau); x=e2(Y[0]/q['XC'],tau); A=np.abs(np.fft.fft(h*np.exp(-1j*np.pi*sg))); B=np.abs(np.fft.fft(G)); print('al',al,'w',w,'x %.3f..%.3f'%(x.min(),x.max()),'h',A[[8,16,24,32,48,64]]/A.max(),'log G',B[[8,16,24,32,48,64]]/B.max())
