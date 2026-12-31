"""Pairs with ordered initial mass (m2>=m1, mu2>=mu1 for all r) whose outcomes are in the reverse order; plus order violation for small data."""
import numpy as np, json
from shells import run,bis,ops
from evo import gauss
from convex import rk
N=96;o=ops(N);R=2.;r=o.x*R
def th(h): return h-o.A@h
h1=gauss(r,1.,1.,.3);t1=th(h1)
t2=np.sqrt(t1**2+(.04*r)**2*np.exp(-((r-1)/.6)**2))-.04*r*np.exp(-((r-1)/.6)**2/2)*0
# smooth version, theta2^2 >= theta1^2 pointwise; phi2 = int theta2/s
h2=t2+ (R*o.J)@np.where(r>0,t2/np.where(r>0,r,1),.04*np.exp(-(1/.6)**2/2))
res={}
for n in(64,96):
    f=lambda c,h:run(c*np.array(h),R,n)[0]
    oo=ops(n);I=lambda h:o.ev(h,oo.x)
    a1=bis(lambda c:f(c,I(h1)),0,2,18);a2=bis(lambda c:f(c,I(h2)),0,2,18);res[n]=(a1,a2);print(n,'threshold amplitude of h1, h2:',a1,a2)
a1,a2=res[96]
if a1<a2: lo,hi,cl,ch=h1,h2,a1*1.1,a2*.9          # lo collapses, hi disperses
else:     lo,hi,cl,ch=h2,h1,a2*1.1,a1*.9
def mm(h): b,g,gb=o.geo(h);return 1-gb/g
mu_l,mu_h=mm(cl*lo),mm(ch*hi);i=r>.1
out=dict(thresholds=res,collapsing='h1' if a1<a2 else 'h2',c_low=cl,c_high=ch,min_ratio_mu=float((mu_h[i]/mu_l[i]).min()),min_theta2_margin=float((th(ch*hi)**2-th(cl*lo)**2).min()),
 out_low=run(cl*lo,R,N),out_high=run(ch*hi,R,N),mu_low=mu_l.tolist(),mu_high=mu_h.tolist(),r=r.tolist())
json.dump(out,open('massorder.json','w'),default=float);print({k:v for k,v in out.items() if k[:3]!='mu_' and k!='r'})
# small data: theta1=r e, theta2=(3r-2r^2/3) e on [0,3]
e=.01;x=o.x*3;A,B=2*x*e,(6*x-x*x)*e;Ra=Rb=3.;u=0;d=.002
print('u=0  min(m2/m1)',(mm(B)[1:]/mm(A)[1:]).min())
while u<3-1e-9: A,Ra=rk(o,A,Ra,d);B,Rb=rk(o,B,Rb,d);u+=d
print('u=3  mu1,mu2 at r=1.49:',o.ev(mm(A),1.49/Ra),o.ev(mm(B),1.49/Rb),'flat formula m2/m1=0.6 at 1.5')
