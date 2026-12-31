"""Smallest number n of half periods with G_n < r1 for weak interiors, long domain (n(1-<a>)H < X), norms beta=.9,.95."""
from core import *
for nm,X,d in (('path 0.3',46.,.09),('path 0.3',46.,.07),('path 0.2',90.,.12),('path 0.2',90.,.09)):
    b=make(nm,X,d); H=b.H; a=b.amean(); P0b,P=b.map(0.,(0.,1.)); z=np.linalg.eigvals(b.map(.8*a/(1-a),(1.,))[0]); r=np.log(abs(z).max())/H; B=basis(b.G.xi,.25,X-1.)
    for be in (.9,.95):
        g=gram(b,b.t0,be); Y=B@np.linalg.inv(np.linalg.qr(g@B)[1]); Y0=Y; o=[]
        for n in range(1,int(X/H/(1-a))+1):
            Y=P@Y; Y0=P0b@Y0
            if n in (1,2,4,8,12,16,24,32,48): s=np.linalg.svd(g@Y,compute_uv=False); G=np.log(s[0]*s[1])/2/n/H; T=np.log(np.linalg.norm(g@Y0,2))/n/H; o.append('n%d G%.3f T%.3f%s'%(n,G,T,' *' if G<r else ''))
        print(nm,X,d,'<a> %.3f r1 %.4f beta %.2f ess %.3f |'%(a,r,be,a+(1-a)*(1-be)/2),'; '.join(o),flush=True)
