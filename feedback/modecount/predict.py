"""Rates predicted without a fitted number: plateau waves, exact transition factor, core curve of the background.
Y(U,V)=sum_j c_j int q^(-nu_j-1) w(q) exp(qU-3|V|/(4q)) dq, nu_j=nu+i pi(2j+1)/log L, w(q)=prod_{i>=1} gt(q/L^i),
gt=(m-3/2)/(m+3/2) Gamma(1+m)Gamma(m)/Gamma(m+1/2)^2, m=(sqrt3/2)[p(1-k0)+q(1+k0)], p=3/(4q). Y=0 on the core curve. rate=1+nu log L/H.
argument 1: log X_eff; argument 2: 0 switches the transition factor off (gt=1, integer spacing 2 pi i/log L)"""
import sys; from geom import *
def gt(q):
    p=.75/q; m=(p*(1-k0)+q*(1+k0))*3**.5/2; return (m-1.5)/(m+1.5)*np.exp(loggamma(1+m)+loggamma(m)-2*loggamma(m+.5))
def lw(q,n=14):
    w=np.ones_like(q)
    for i in range(1,n): w=w*gt(q/lam**i)
    return w
th0=2.4
def path(r,n=240,nr=90):
    x,g=np.polynomial.legendre.leggauss(n); th=th0*x; s,gs=np.polynomial.legendre.leggauss(nr); s=(s+1)*1.6; gs=gs*1.6   # log radius up to 3.2
    lq=np.r_[s-1j*th0,1j*th,s+1j*th0]; d=np.r_[-gs,1j*th0*g,gs]; return np.log(r)+lq,d/(2j*np.pi)
def setup(c,n=40,on=True):
    s=np.linspace(c['t'][0],c['t'][-1],n); U=np.interp(s,c['t'],c['U']); V=-np.interp(s,c['t'],c['V']); Q=[]
    for u,v in zip(U,V):
        lq,d=path(np.sqrt(.75*v/u)); q=np.exp(lq); Q.append((lq,d*(lw(q) if on else 1)*np.exp(q*u-.75*v/q)))
    return s,Q
def sv(nu,s,Q,H,J,on=True):
    c=[]
    for j in range(J):
        im=1j*np.pi*(2*j+1)/L0 if on else 2j*np.pi*j/L0
        f=np.array([(np.exp(-(nu+im)*lq)*d).sum() for lq,d in Q]); g=np.array([(np.exp(-(nu-im)*lq)*d).sum() for lq,d in Q])
        c+= [(f+g).real] if im==0 else [(f+g).real,((f-g)/1j).real]
    A=np.array(c).T*np.exp(-nu*L0*(s-s[0])/H)[:,None]; A=A/np.linalg.norm(A,axis=0); return np.linalg.svd(A,compute_uv=False)[-1]
def getcurve(f,lX):
    for cr in np.arange(.2,2.6,.02):
        c=curve(f,lX,cr); Ub=2*c['H']*lam/(lam-1)
        if c['V'][-1]+(c['U'][-1]-Ub)/lam>0: return c
if __name__=='__main__':
    lX=float(sys.argv[1]); on=sys.argv[2]!='0'
    for n,f in ((2,'s2r'),(3,'s3'),(4,'s4r'),(5,'s5e')):
        c=getcurve(f,lX); H=c['H']; z=np.sqrt(3*c['U']*-c['V']); s,Q=setup(c,on=on); print(n,'crossing %.2f Z %.2f to %.2f'%(c['tc'],z.min(),z.max()),'V %.2f to %.2f'%(c['V'][0],c['V'][-1]))
        L=np.arange(-.3,4.6,.02)
        for J in (1,2,3):
            e=np.array([sv((l-1)*H/L0,s,Q,H,J,on) for l in L]); i=np.where((e[1:-1]<e[:-2])&(e[1:-1]<e[2:]))[0]+1
            print('  J',J,[(round(float(L[k]),2),float('%.1g'%e[k])) for k in i][::-1])
        print('  measured',D[n][1],flush=True)
