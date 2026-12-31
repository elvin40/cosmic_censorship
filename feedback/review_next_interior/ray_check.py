"""NUMERICAL, independent of escape.py. Limit w -> infinity (p_v/p_u -> 0, i.e. ingoing or outgoing radial direction): l = A p_u, p_u constant, so the rate is -|T| d_T log A along u = const (dT = dv/2). Uses only the stored coefficients; no background enters except mu."""
import numpy as np, re
z=np.load('../next_interior/escape_z.npy'); s=open('../rigor/ref/RefA.dat').read(); mu=int(re.search(r'coeff (-?\d+)',s).group(1))*2.**int(re.search(r'TwoExp (-?\d+)',s).group(1))
def A(T,X):
    t=-np.log(-T)/mu; x=X/-T; a=0*x; i=0
    for m in range(-4,5):
        c=np.cos(m*t) if m>=0 else np.sin(-m*t)
        for k in range(10): a=a+(1 if k%2==0 else -1)*z[i]*x**k*c; i+=1
    return -T*a
def rate(tau,xi):
    T=-np.exp(-mu*tau); X=-T*xi; h=1e-6; f=lambda e:np.log(A(T+e,X+e)); return T*(f(h)-f(-h))/2/h
t,x=np.meshgrid(np.linspace(0,2*np.pi,1441),np.linspace(.001,1,1601),indexing='ij'); q=rate(t,x); i=np.unravel_index(q.argmin(),q.shape)
print('min A/|T| %.4f; min rate %.4f at tau %.4f xi %.4f; share below 0.789 %.1e, below 0.6516 %.1e'%((A(-np.exp(-mu*t),x*np.exp(-mu*t))/np.exp(-mu*t)).min(),q[i],t[i],x[i],(q<.789).mean(),(q<.6516).mean()))
tg=2*np.pi*np.arange(48)/48; xf=np.linspace(.004,1-1e-9,41); T2,X2=np.meshgrid(tg,xf,indexing='ij'); print('same quantity on the grid of the author: min rate %.4f'%rate(T2,X2).min())
