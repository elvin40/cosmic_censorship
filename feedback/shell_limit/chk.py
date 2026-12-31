"""checks: (i) int(c-1)du = V-y-r(y,V) - P/V + O(V^-2); (ii) V^2 w(y,V) -> P(y); (iii) core+shell b^2=beta/V: V^2 w(y,zV) -> P/z^2 + beta*Phi*T, and its amplitude derivative"""
from core import *
p=lambda v:(.05+v)**(-.8)*np.exp(-v**4)*(1-1.5*v)
def raw(v,vp,h,s):
    H=np.zeros((2,len(v)));H[0]=s*h;H[1]=h;A,E,C,T,last,n=go(v,vp,H,store=2,jump=1e9);assert last>=len(v)-1;return A
s=.9
for V in (100,1000,10000):
    for N in (801,1601):
        v,vp=grid2(V,N,.1);h=hof(p,v);A=raw(v,vp,h,s);o=quant(v,vp,h,s);out=[]
        for y0 in (.05,.3,1.,3.):
            i=np.argmin(abs(v[::2]-y0));y=v[2*i];S=V-y-A[i,1,0,-1];w=-A[i,0,0,-1]/vp[-1];wd=-A[i,0,1,-1]/vp[-1]
            out.append(tuple(float('%.6g'%x) for x in (o['Sy'][i],S+o['P'][0][i]/V,V*V*w,o['P'][0][i],V*V*wd,o['P'][1][i])))
        print('(i)(ii) V',V,'N',N,out,flush=True)
beta,z=2.,1.5
for V in (300,3000,30000):
    b=np.sqrt(beta/V);sh=lambda x:np.exp(-((x-1)/.12)**2)
    v,vp=grid2(2*V,2401,.1);h=hof(p,v)+b*sh(v/V)*(v/V>.5);A=raw(v,vp,h,s);o=quant(v,vp,h,s)
    x=np.linspace(0,z,40001)[1:];H=sh(x)*(x>.5);cum=lambda f:np.concatenate([[0],np.cumsum((f[1:]+f[:-1])/2)*(x[1]-x[0])]);th=H-cum(H)/x;Phi=cum(th**2)[-1]/z**2
    v0,vp0=grid2(3000,1601,.1);q=quant(v0,vp0,hof(p,v0),s);j=np.argmin(abs(v-z*V));zz=v[j]/V;out=[]
    for y0 in (.3,1.):
        i=np.argmin(abs(v[::2]-y0));y=v[2*i];w=[-A[i,0,m,j]/vp[j] for m in (0,1)]
        P=[np.interp(y,v0[::2][:-1],q['P'][m]) for m in (0,1)];T=[np.interp(y,v0[::2][:-1],q['T'][m]) for m in (0,1)]
        lim=P[0]/zz**2+beta*s*s*Phi*T[0];limd=P[1]/zz**2+beta*Phi*(2*s*T[0]+s*s*T[1]);out.append(tuple(float('%.6g'%a) for a in (V*V*w[0],lim,V*V*w[1],limd)))
    print('(iii) V',V,out,flush=True)
