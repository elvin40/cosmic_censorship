"""Final assembly in the common norm. RIGOROUS: defect (integers), K2, |S Gamma_1|, bilinear constant; the allowed beta. args: sol.pkl k1 k2 g0,g1,g2,g3 [Z B] (Z,B from the column test: beta=B/(1-Z))"""
import sys,pickle
from exact import *
from refine import digits
from common import Norm
d=pickle.load(open(sys.argv[1],'rb')); w,mi,e=d['w'],d['mu'],d['e']; g=[float(x) for x in sys.argv[4].split(',')]; k1,k2=float(sys.argv[2]),float(sys.argv[3]); N=Norm(k1,k2,g); mu=float(Fr(mi,2**e)); assert int(w[3][0][1,0])==0
hi=lambda x:Fr(int(np.ceil(x*10**6))+1,10**6)           # rational >= the double x
r=residual(w,mi,e); n=upnorm(r,4*2**(2*e),hi(k1),hi(k2)); dl=sum(Fr(a)*b for a,b in zip(g,n)); K2=Fr(N.K2(mu)); c=K2*((1+Fr(N.gam()))/2+Fr(N.quad())); Y=K2*dl; bm=(1/(4*Y*c)); bm=float(bm)**.5*(1-1e-9)
print('norm',k1,k2,g,'\nRIGOROUS defect %.3e K2 %.4g gamma1 %.4g bilinear %.4g c %.4g Y %.3e : closes if beta < %.4g'%(up(dl),K2,N.gam(),N.quad(),c,up(Y),bm))
if len(sys.argv)>5:
    Z,B=map(float,sys.argv[5:7]); b=B/(1-Z)*(1+1e-12); R=up(2*b*float(Y)*(1+1e-12)); print('beta = %.4g'%b,'closes:',b<bm,'radius %.3e'%R); P,m,a=digits(w,mi,e); pi=flint.arb.pi(); x=flint.arb(0,R); K=P/2+2*pi*x*(1+1/min(1,min(g))); mb=m+x; print('2K in',(2*K).str(20),' <a> in',(1-2*pi*mb/K).str(20))
