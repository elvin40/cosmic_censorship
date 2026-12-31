# K(y;V) = delta log 1/(V-y) + kappa sum_m sum_j A(2^m y-j) B(2^m V-j): checks for MINIMAL.md
import numpy as np
S=lambda t:(lambda t:t**3*(10-15*t+6*t*t))(np.clip(t,0,1))
dS=lambda t:(lambda t:30*t*t*(1-t)**2)(np.clip(t,0,1))
A=lambda p:S(2*(p+1)); dA=lambda p:2*dS(2*(p+1))
B=lambda q:1-S(q); dB=lambda q:-dS(q)
de,ka=.1,.2
def K(y,eta):  # returns K, eta K_y, -eta K_V ; V=y+eta
    k=-de*np.log(eta); ky=de+0*y; kv=de+0*y
    for m in range(0,int(np.ceil(np.log2(2/eta.min())))+1):
        p=(2.**m*y)%1; q=p+2.**m*eta    # integer part removed; j runs over neighbors
        for j in range(-1,4):
            k=k+ka*A(p-j)*B(q-j); ky=ky+ka*eta*2.**m*dA(p-j)*B(q-j); kv=kv-ka*eta*2.**m*A(p-j)*dB(q-j)
    return k,ky,kv
rng=np.random.default_rng(1); n=200000
V=rng.uniform(1,2,n); eta=2.**rng.uniform(-22,-1,n)
k,ky,kv=K(V-eta,eta)
print('eta K_y min,max',ky.min(),ky.max(),' -eta K_V min,max',kv.min(),kv.max())
print('min F|K_V| (must be bounded below)',(np.exp(-k)*kv/eta).min())
h=1e-4; kp=K(V-eta*(1-h),eta*(1-h))[0]; km=K(V-eta*(1+h),eta*(1+h))[0]
print('derivative check',abs((kp-km)/(2*h)-ky).max())
f=lambda u:B(u)+A(u-1); u=np.linspace(0,1,100001)
b=de+ka*f(u).mean()/np.log(2); print('f range',f(u).min(),f(u).max(),'mean rate beta',b,'max rate',de+ka*f(u).max()/np.log(2))
print('orbit averages of f: fixed point 0:',f(0.),' orbit 1/3,2/3:',(f(1/3)+f(2/3))/2)
# mean identity: E[K(y;V-tau)-K(y;V)] = beta log(eta/(eta-tau))
for e in (2.**-10,2.**-10*1.37,2.**-16):
    for r in (.3,.8):
        y=V-e; d=K(y,np.full(n,e*(1-r)))[0]-K(y,np.full(n,e))[0]; print(e,r,'min',d.min(),'mean',d.mean(),'pred',b*np.log(1/(1-r)))
# scale-to-scale increments for single V: do not settle
for v in (np.sqrt(2),np.pi/2):
    e=2.**-np.arange(4,24); kk=np.array([K(np.array([v-x]),np.array([x]))[0][0] for x in e]); print(v,np.round(np.diff(kk),3))
# the minimizer of the mean rate: dyadic V has constant increments delta log2 + kappa f(0)
for v in (1.5,1.375,1+1/3):
    e=2.**-np.arange(4,24); kk=np.array([K(np.array([v-x]),np.array([x]))[0][0] for x in e]); print('V',v,np.round(np.diff(kk),4)[:8],'expected at dyadic',de*np.log(2)+ka)
