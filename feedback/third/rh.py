"""where the matching residual of a twom solution sits: field and harmonic"""
from twom import *; np.set_printoptions(precision=1,linewidth=200)
for f in sys.argv[1:]:
    s,u=loadm(f); r=s.res(u).reshape(4,s.nt)*np.sqrt(s.nt); print(f,s.K,s.nt,'res',np.linalg.norm(r)/np.sqrt(s.nt)); j=np.arange(s.nt)/s.nt
    for i,n in enumerate(('h','ph','G','B')): a=np.abs(np.fft.fft(r[i]*(np.exp(-1j*np.pi*j) if i<2 else 1)))/s.nt; print('  ',n,a[:s.nt//2+1])
    K=s.K; am=lambda c:np.hypot(c[:K],c[K:]); n=u[s.iN]; print('   amps center',am(u[s.iA])/am(u[s.iA])[0]); print('   N',np.hypot(n[1:K],n[K:])/n[0]); print('   ph1',am(u[s.iB])/am(u[s.iB])[0])
