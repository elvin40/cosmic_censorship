"""(1) packet, fine steps in the gap; (2) profiles frozen to a constant on [0,rho]: then M1=0 at r1=rho and one amplitude s1 gives all s>=s1; (3) exact step 1_{v>1}; (4) comparison with Theorem 5 of the other effort (claimed, unrefereed)."""
import upper;from upper import *
from scipy.integrate import quad
q=None
S=S0['packet'];o=dict(S0)
S0['packet']=S*10.5;a=run('packet',1.55,1.002,False);S0['packet']=S;s=a[:,0]*10.5;bad=s[a[:,1]<1.002];print('packet fine: min ratio %.4f'%a[:,1].min(),'fails on',(bad.min(),bad.max()) if len(bad) else None)
for n,rho in (('pulse',.25),('pair',.2),('packet',.25),('step',.4)):
    R,h,hp=P[n];P[n]=(R,lambda v,h=h,rho=rho:h(np.maximum(v,rho)),lambda v,hp=hp,rho=rho:np.where(v<rho,0,hp(v)))
    x=np.unique(np.r_[0,np.linspace(rho,R,40001)]);H=P[n][1](x);ph=np.r_[H[0],cum(H-H[0],x)[1:]/x[1:]+H[0]];A=cum(np.r_[0,(H-ph)[1:]**2/x[1:]],x);y=np.r_[0,x[1:]]
    def rat(s):
        d=s*s*np.diff(A);w=np.diff(x);qq=np.where(d>1e-8,-np.expm1(-d)/np.where(d>1e-8,d,1),1-d/2)*w;I=np.zeros(len(x))
        for i in range(len(d)): I[i+1]=I[i]*np.exp(-d[i])+qq[i]
        t=rho/x[1:];ok=(t<1)&(t>1/np.e)
        with np.errstate(all='ignore'): return np.nanmax(np.where(ok,(x-I)[1:]/x[1:]/etac(t),0))
    s=S0[n]
    while rat(s)<1.002: s*=1.05
    s1=s/S0[n]
    for inner in (False,True):
        a=run(n,s1*1.03,1.01,inner);bad=a[a[:,1]<1.002,0];print(n,'frozen on [0,%.2f]'%rho,'size of change',abs(h(np.linspace(0,rho,99))-h(rho)).max(),'one-pair s1/s*=%.2f'%s1,'inner regular' if inner else 'no inner condition','valid for all s/s* >= %.3f'%(bad.max()*1.01 if len(bad) else 1.),flush=True)
def xi(s,r): return r-np.exp(-s*s/2*(1-1/r**2))-quad(lambda p:np.exp(-s*s/2*(p**-2-r**-2)),1,r,epsabs=1e-12)[0]
def rs(s): return max(xi(s,r)/r/etac(1/r) for r in np.linspace(1.005,2.7,400))
lo,hi=1,6
for _ in range(30):
    m=(lo+hi)/2;lo,hi=(lo,m) if rs(m)>=1 else (m,hi)
print('exact step: s_plus =',hi,'at r2',max(np.linspace(1.005,2.7,400),key=lambda r:xi(hi,r)/r/etac(1/r)))
# (4) bound of 2D/d by Theorem 5: (sqrt(c+1)+sqrt((1+e)(S+1/c)/2)+sqrt(log(1+1/e)))^2, S=log(r1/(cd))
c=np.geomspace(.02,50,200)[:,None];e=np.geomspace(.005,50,200)[None,:]
def T5(Q):  # Q=r1/d
    S=np.log(Q/c);v=(np.sqrt(c+1)+np.sqrt((1+e)*(S+1/c)/2)+np.sqrt(np.log(1+1/e)))**2;return np.where(S>=0,v,np.inf).min()
print('r1/d, Theorem 5 bound of 2D/d, two-sphere criterion (T), largest possible value r2/d')
for Q in (.6,1,3,10,30,100,1e3,1e4,1e6,1e10,1e20,1e40): 
    t=Q/(1+Q);dl=1/(1+Q);print('%.1e'%Q,round(float(T5(Q)),3),round((np.log1p(1/Q)*(1+Q)+np.log(1+Q)-np.log(1)+ -np.log1p(1/Q)*1+np.log(np.e-1)),3) if 0 else round(float((-t*np.log(t)*(1+Q))+np.log(1+Q)+np.log(np.e-1)),3),1+Q)
