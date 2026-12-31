import sys;sys.argv=[sys.argv[0],'0','0','0']
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from drop import *
def prof(p,N,eps=None):
    v,vp,h=data(p,N);c=series(v,vp,h/np.max(abs(h)));k=N-1;y=v[::2];print(np.round(p,3),'N',N,'v=1:  y, c1, c2, c3, S3, R3, R4, W4/W2^2')
    for t in (1e-5,1e-4,3e-4,1e-3,2e-3,4e-3,1e-2,3e-2,.07,.2,.4,.7,.95):
        i=np.argmin(abs(y-t));a=[q[i,k] for q in c]
        if a[0]>0: print('  %.3g'%y[i],*['%.4g'%z for z in (*a[:3],a[2]-a[1]**2/2/a[0],a[0]*a[2]/a[1]**2,a[0]**2*a[3]/a[1]**3,a[1]/a[0]**2)])
if __name__=='__main__':
    p=np.array([3.9063,2.2884,.0051,-1.3542,-.4301,-.3226,.2466,.9674,.1841])
    prof(p,801);prof(p,1601)
