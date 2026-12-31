"""PAIRING 8.3: K at fixed (u,v) as function of sigma; and at fixed labels (y,v). Own evolution (core.cone)."""
from core import *
sys.path.insert(0,FB+'scan');from ev import G
@nb.njit(cache=True,error_model='numpy')
def hist(v,h0,m):
    N=len(v);h=h0.copy();K=np.zeros(N);a=np.zeros(N);b=np.zeros(N);c=np.zeros(N);e=np.zeros(N);A=np.zeros((10,N));f=np.zeros(N);O=np.zeros((2,N));u=0.
    for i in range(m):
        O[0,i]=u;O[1,i]=K[m];k0=K[i];cone(v,h,K,f,i,N,A,a,b);d=v[i+1]-v[i];hp=h+d*b;Kp=K+d*a;cone(v,hp,Kp,f,i+1,N,A,c,e)
        for j in range(i+1,N): h[j]+=d*(b[j]+e[j])/2;K[j]+=d*(a[j]+c[j])/2
        u+=d*(np.exp(-k0)+np.exp(-K[i+1]))
    O[0,m]=u;O[1,m]=K[m];return O[:,:m+1]
for z in (-.02,-1e-3,1e-3,.02):
    for N in (400,800):
        v=np.linspace(0,6.1,N+1);x=G(v+1e-300,1,.3);y=G(v+1e-300,5.5,.2);h=x*thr(v,x)-.9717*(1+z)*y*thr(v,y);s=thr(v,h);m=int(round(5.429/6.1*N));o=[]
        for t in (.8730,.9215,.9700): O=hist(v,h*s*np.sqrt(t),m);o.append(float(np.interp(8.83,O[0],O[1])) if O[0][-1]>=8.83 else np.nan)
        print(z,N,'K',np.round(o,5),'second difference %.5f'%(o[0]-2*o[1]+o[2]),flush=True)
