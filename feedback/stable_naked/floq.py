"""Multipliers of an echoing solution with drift: linearized flow over one period on polynomials in x in [0,1] (operators of ../third/dss.py). Input = state stored by second.py. floq.py FILE NT NE K nx,.. steps"""
import sys,os; os.environ.setdefault('OMP_NUM_THREADS','4'); sys.dont_write_bytecode=True
import numpy as np
from scipy.linalg import expm
D=os.path.dirname(os.path.abspath(__file__)); f=os.path.abspath(sys.argv[1]); nt,ne,k=map(int,sys.argv[2:5]); sys.path[:0]=[D+'/../third',D+'/../ladder']
import dss; from full import S
z=np.load(f); h,P,kp,W=z['h'],float(z['P']),float(z['kap']),z['W']; s=S(nt,ne,k,.04,W=W,X1=1.04); assert abs(s.x-z['x']).max()<1e-12
kk=np.fft.fftfreq(nt,1/nt); T=s.t(P); hp=h-kp*T[:,None]*0   # h stored = periodic part
for nx in map(int,sys.argv[5].split(',')):
    p=dss.Prob(4,nx); o=p.o; x=o.x; Y=h@s.ev(np.clip(x,0,1)).T; c=np.fft.fft(Y,axis=0)/nt; m=int(sys.argv[6])
    # sigma(t): invert T/P = sigma + periodic
    sg=np.arange(nt)/nt; d=np.fft.fft(T/P-sg)/nt; g=lambda s_:s_+np.real(np.exp(2j*np.pi*np.outer(s_,kk))@d)
    def F(t):
        q=np.atleast_1d(t)/P; r=q.copy()
        for _ in range(200):
            e=g(r)-g(np.zeros(1))-(q); r=r-.5*e
            if abs(e).max()<1e-13: break
        return np.real(np.exp(2j*np.pi*np.outer(r,kk))@c)
    dt=P/m; r3=np.sqrt(3)/6; TT=np.concatenate([(np.arange(m)+.5-r3)*dt,(np.arange(m)+.5+r3)*dt]); H=F(TT); M=np.eye(nx); f0=None
    # check of the background equation at the sample times
    q=np.linspace(0,P,64,endpoint=False); e=1e-4; res=(F(q+e)-F(q-e))/2/e+kp-dss.rhs(o,F(q),False)
    for i in range(m): L=dss.rhs(o,H[[i,m+i]],True)[1]; M=expm(dt/2*(L[0]+L[1])+np.sqrt(3)/12*dt*dt*(L[1]@L[0]-L[0]@L[1]))@M
    w=np.linalg.eigvals(M); w=w[np.argsort(-abs(w))][:14]; a=(s.cone(h,P)['am'] if False else None)
    print(os.path.basename(f),'nx',nx,'steps',m,'P %.6f residual of the equation %.1e'%(P,abs(res).max()),'rates (arg/pi):',' '.join('%.4f(%.2f)'%(np.log(abs(v))/P,np.angle(v)/np.pi) for v in w),flush=True)
