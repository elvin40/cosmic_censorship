"""Validation tables. Sections: 1 convergence, 2 weak field K_2 (exact kernel) and W_4 (quick_w4), 3 first cell / near arrival / last cell for ref and dn, 4 first cone rate."""
from ref import *;import sys
sys.path[:0]=['../review_scan','..','../review_four'];import dn,quick_w4,s4
from scipy.interpolate import CubicSpline
from scipy.integrate import solve_ivp,quad
f=lambda v:v*np.exp(-((v-1.2)/.35)**2);s0=1.128445968686
print('1 convergence, amplitude x of threshold. K at labels 0.75,1.5,2.25,3; central time U(3); max |c|')
for x in (.3,.9,.99):
    P=[]
    for N in (129,257,513,1025,2049):
        v,vp=lin(3.,N);A,E,C,T,last,n=go(v,vp,x*s0*f(v));K=Klog(E,vp[::2])[0];U=2*C[:,0]/vp[::2]*(vp[::2]*2);w=np.ones(len(U));w[1:-1:2]=4;w[2:-1:2]=2;m=(len(U)-1)//4
        P.append((np.r_[K[[m,2*m,3*m,4*m]],(U*w).sum()/3],np.nanmax(C[:,8]),np.nanmax(abs(C[:,2]))))
    for i in range(4):
        d=abs(P[i][0]-P[i+1][0]);e=d if i==0 else e;print(' x %.2f N %5d diff to next: K %.2e U %.2e'%(x,(129,257,513,1025)[i],d[:4].max(),d[4]),'order K %.2f U %.2f'%(np.log2(o[0]/d[:4].max()),np.log2(o[1]/d[4])) if i else '','max|c| %.2e center %.2e'%P[i][1:],'order c %.2f'%np.log2(P[i-1][1]/P[i][1]) if i else '');o=(d[:4].max(),d[4])
print('2 weak field: W=1-e^-K at arrival, series in s from ref (order 4) against exact K_2 kernel and W_4 formula, V=1')
def K2(h):  # exact double integral J (h-h')^2/4 by Gauss-Legendre on the triangle: K2 = int_0^V (V-y)^-2 int_y^V (h-mean)^2
    x,w=np.polynomial.legendre.leggauss(60);t=(x+1)/2;w=w/2;y=t;o=0.
    for yi,wi in zip(t,w):
        z=yi+(1-yi)*t;g=h(z);m=(w*g).sum();o+=wi*(w*(g-m)**2).sum()/(1-yi)
    return o
tests={'gauss':lambda x:np.exp(-((x-.5)/.15)**2),'x':lambda x:x,'x^2':lambda x:x*x,'two opp':lambda x:np.exp(-((x-.3)/.1)**2)-.7*np.exp(-((x-.7)/.08)**2),'sin':lambda x:np.sin(12*x)}
for n,g in tests.items():
    o=[]
    for N in (101,201,401):
        v,vp=lin(1.,N);H=np.zeros((5,N));H[1]=g(v);A,E,C,T,last,q=go(v,vp,H);W=-E[:,-1]/vp[-1];o.append((W[2],W[4]))
    w=[quick_w4.W24(g(np.linspace(0,1,m))) for m in (401,801)];e4=w[1][1]+(w[1][1]-w[0][1])/3
    print(' %-8s K2 exact %.10f ref'%(n,K2(g)),' '.join('%.10f'%q[0] for q in o),'| W4 formula(extrap) %.8f ref'%e4,' '.join('%.8f'%q[1] for q in o))
print('3 rate K_y in the cell next to the center, linear data h=b v on the first cone, b=1e-3: ratio to b^2 (v-y)/12. exact limit 1')
b=1e-3;N=201;v,vp=lin(1.,N)
kd=np.zeros(N);F=np.zeros(N);o=np.zeros(3);dn.rhs(v,b*v,0*v,0,N,kd,F,o);print(' dn  cells 1..6',np.round(kd[1:7]/(b*b*v[1:7]/12),4))
def rate(i,n,N,h,D=None):
    X,k=first(vp,np.atleast_2d(h));e=np.zeros((3,1,N));W=np.zeros((11,1,N));rhs(vp,np.zeros((1,N)),X,k,i,n,e[0],e[1],e[2],W);return -e[0][0]/vp/vp,W[4,0],W[1,0],k[0]
print(' ref cells 1..6',np.round(rate(0,N,N,b*v)[0][1:7]/(b*b*v[1:7]/12),6))
for L in (2,3,4,5):
    kd[:]=0;i=N-L;dn.rhs(v,b*v,0*v,i,N,kd,F,o);d=v[i+1:]-v[i];print(' only %d rays left (cone %d): dn'%(L,i),np.round(kd[i+1:]/(b*b*d/12),4),'ref',np.round(rate(i,N,N,b*v)[0][i+1:]/(b*b*d/12),6))
print(' last cell, dn: b, max mu reported (limit 1/2); exact mu at the outer sphere for the same linear data; ref 2m/r from k of the exact cone')
for b in (1.,10.,30.,60.):
    dl=v[-1]-v[-2];dn.rhs(v,b*v,0*v,N-2,N,kd,F,o);x=b*b*dl*dl/8;ex_=1-quad(lambda t:np.exp(x*(t*t-1)),0,1)[0]   # th=b r/2, g=exp(b^2 r^2/8)
    vv=np.array([0,dl]);Xq,kq=first(np.full(2,dl),b*vv[None]);print('  b*cell %.2f dn %.5f exact %.5f'%(b*dl,o[0],ex_))
print('  growth: b*cell=1,3,10,100 -> dn', [round((lambda g:.5-.5/g)(np.exp(min((q/2)**2/2,700.))),5) for q in (1,3,10,100)],'exact',[round(1-quad(lambda t:np.exp(q*q/8*(t*t-1)),0,1,points=[.9,.99,.999],limit=500)[0],5) for q in (1,3,10,100)])
print('4 rate at y=0 against ODE integration (rtol 1e-12), h=0.9*s0*f, v=1.5,3')
h=lambda r:.9*s0*f(r)
def ode(V):
    def g(r,y): p=y[0]/r;t=h(r)-p;return [h(r),t*t/r,np.exp(y[1])]
    r0=1e-6;q=solve_ivp(g,(r0,V),[h(r0)*r0/2,0,r0],rtol=1e-12,atol=1e-15,method='DOP853').y[:,-1];return (np.exp(q[1])-q[2]/V)/V
for N in (101,201,401,801):
    v,vp=lin(3.,N);k=rate(0,N,N,h(v))[0];print('  N',N,'relative error',k[(N-1)//2]/ode(1.5)-1,k[N-1]/ode(3.)-1)
print('5 near arrival, evolved data 0.9 of threshold: K_y(y,v)*12/(h_v(y,y)^2 (v-y)) for v-y = 1,2,4,8 cells; h_v from phi_x: h_v=2 phi_x at the center')
for N in (401,1601):
    v,vp=lin(3.,N);A2,E,C,T,last,n=go(v,vp,h(v),store=2);D=A2[:,0,0]
    for y in (.6,1.2,1.8):
        i=int(round(y/3*(N-1)/2));i2=2*i
        r=A2[i,1,0];nu=A2[i,2,0];m_=A2[i,3,0];k_=A2[i,4,0];l=D[i]+vp;q=np.arange(i2+1,i2+9);Ky=-(2*m_[q]*k_[q]/r[q]**2*nu[q])/l[q]/vp[0];b=2*C[i,9]/vp[0]
        print('  N %d y %.1f'%(N,y),np.round(Ky*12/(b*b*(v[q]-v[i2])),5))
print('6 mass flux on the ray v=3 (not used by the scheme): m(y)-m(0) against int r_v r k_u/(2 k^2) du, 0.9 of threshold; relative to m(0). And max |c| over all spheres')
for N in (129,257,513,1025):
    v,vp=lin(3.,N);A,E,C,T,last,n=go(v,vp,h(v),store=2);x=np.arange(0,N,2)[:-1];a=A[:-1,:,0,-1];ku=CubicSpline(x,a[:,4]).derivative()(x);F=(a[:,0]+vp[-1])*a[:,1]*ku/(2*a[:,4]**2);I=CubicSpline(x,F).antiderivative()(x);print('  N %d'%N,'error %.2e'%(abs(a[:,3]-a[0,3]-I).max()/a[0,3]),'m(0) %.6f'%a[0,3],'max|c| %.2e'%C[:,8].max())
