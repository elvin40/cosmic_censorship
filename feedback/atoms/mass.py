"""Negative control: massive field, Ric = 2 dphi dphi + m^2 phi^2 g, box phi = m^2 phi. (r gbar)_r = g(1-m^2 r^2 phi^2), K_y = C gbar_r, h_y = K_y theta - C m^2 g r phi. m=0 must reproduce flds.evo.
Midpoint tests of the surviving quantities, and of the monotone interpolation in the chart (r phi, r). mass.py npairs nproc"""
from flds import *;import sys
from multiprocessing import get_context
@nb.njit(cache=True,error_model='numpy')
def mc(v,h,K,i,N,m2,R,P,LG,LB,kd,F):
    lam=np.exp(-K[i]);C=lam;r=I=L=J=0.;tp=qp=0.;gp=1.;wp=1.;lp=lam;hp=h[i];R[i]=0;P[i]=h[i];LG[i]=0;LB[i]=0;kd[i]=0;F[i]=0;mm=0.
    for j in range(i+1,N):
        d=v[j]-v[j-1];l=np.exp(-K[j]);dr=d*(l+lp)/2;r+=dr;I+=dr*(h[j]+hp)/2;p=I/r;t=h[j]-p;q=t*t/r;L+=dr*(q+qp)/2;g=np.exp(L);w=g*(1-m2*r*r*p*p);J+=dr*(w+wp)/2
        kd[j]=C*(w-J/r)/r;F[j]=kd[j]*t-C*m2*g*r*p;R[j]=r;P[j]=p;LG[j]=L;LB[j]=np.log(max(J/r,1e-300));m=1-J/r/g
        if not m<=mm: mm=m
        lp=l;hp=h[j];tp=t;qp=q;gp=g;wp=w
    F[i]=0;return mm
@nb.njit(cache=True,error_model='numpy')
def mevo(v,h0,K0,i0,m2):
    N=len(v);A=np.full((7,N,N),np.nan);h=h0.copy();K=K0.copy();a=np.zeros(N);b=np.zeros(N);c=np.zeros(N);e=np.zeros(N);T=np.zeros((4,N));mx=0.
    for i in range(i0,N):
        A[4,i,i:]=K[i:];A[5,i,i:]=h[i:];m=mc(v,h,K,i,N,m2,A[0,i],A[1,i],A[2,i],A[3,i],a,b);A[6,i,i:]=a[i:];mx=max(mx,m)
        if not m<.9999: return A,1.
        if i==N-1: break
        d=v[i+1]-v[i];hp=h.copy();Kp=K.copy()
        for j in range(i+1,N): hp[j]+=d*b[j];Kp[j]+=d*a[j]
        mc(v,hp,Kp,i+1,N,m2,T[0],T[1],T[2],T[3],c,e)
        for j in range(i+1,N): h[j]+=d*(b[j]+e[j])/2;K[j]+=d*(a[j]+c[j])/2
    return A,mx
def qs(A):
    r,ph,L,Lb,K,H,k=A;om=np.exp(Lb-L);lam=np.exp(-K);N=len(K);I=np.arange(N);y=I[:,None]/(N-1);v=I/(N-1);s=np.triu(np.ones((N,N),bool),N//40);s[:,::max(1,N//80)]&=True
    with np.errstate(all='ignore'):
        q={'-r':-r,'1-lam':1-lam,'sqrt(1-lam)':np.sqrt(1-lam),'sqrt(v-y-r)':np.sqrt(v-y-r),'K':K,'K-log om':K-np.log(om),'K+L':K+L,'K+log gbar':K+Lb,'-log(r-M)':-np.log(r*om)}
    q={n:np.where(s,x,np.nan) for n,x in q.items()};Kc=np.diag(K);q['K(V,V)']=Kc;q['-lam(V,V)']=-np.exp(-Kc);q['sqrt(1-lam(V,V))']=np.sqrt(np.maximum(1-np.exp(-Kc),0));return q
def mthr(v,h,m2):
    z=np.zeros(len(v));a=.01/np.abs(h).max();ok=lambda s:mevo(v,s*h,z,0,m2)[1]<.9999
    while ok(a) and a<1e3:a*=1.3
    lo,hi=a/1.3,a
    while hi-lo>1e-4*hi:
        x=(lo+hi)/2
        if ok(x): lo=x
        else: hi=x
    return lo
def job(a):
    sd,ms,N=a;m2=ms**2;g=np.random.default_rng(900+sd);v=np.linspace(0,1,N);z=np.zeros(N);vs=np.linspace(0,1,161);f=[rnd(g),rnd(g)];s=[mthr(vs,x(vs),m2) for x in f];x=g.choice([.3,.6,.9,.97],2);h=[x[0]*s[0]*f[0](v),x[1]*s[1]*f[1](v)*g.choice([-1,1])]
    if sd%2: h[1]=h[0]+.05*h[1]
    A=[mevo(v,q,z,0,m2) for q in (h[0],h[1],(h[0]+h[1])/2)]
    if A[0][1]>.9999 or A[1][1]>.9999: return None
    if A[2][1]>.9999: return sd,'midpoint not regular'
    A=[q[0] for q in A];Q=[qs(q) for q in A];o={}
    for n in Q[0]:
        q1,q2,qm=[q[n] for q in Q];D=q1+q2-2*qm;w=abs(q1-qm)+abs(q2-qm)+1e-4*np.nanmax(abs(qm-qm[np.isfinite(qm)].flat[0]))+1e-300;o[n]=(max(0,-np.nanmin(D))/np.nanmax(abs(D)),np.nanmax(-D/w))
    st=(N-1)//10;E=[]
    for y in range(0,N-1,st):
        l=[np.exp(-np.nan_to_num(q[4][y])) for q in A[:2]];lm=(l[0]+l[1])/2;hm=(l[0]*np.nan_to_num(A[0][5][y])+l[1]*np.nan_to_num(A[1][5][y]))/2/lm;B=mevo(v,hm,-np.log(lm),y,m2)[0];E.append([-np.exp(-B[4,-1,-1])]+([-B[0,(N-1)//2,-1]] if y<=N//2 else [np.nan]))
    E.append([Q[0]['-lam(V,V)'][-1]/2+Q[1]['-lam(V,V)'][-1]/2,np.nan]);E=np.array(E);d=np.diff(E,axis=0);o['interp lam(V,V)']=(max(0,-d[:,0].min())/(np.ptp(E[:,0])+1e-300),0);o['interp r(.5,1)']=(max(0,-np.nanmin(d[:,1]))/(np.nanmax(E[:,1])-np.nanmin(E[:,1])+1e-300),0);return sd,o
if __name__=='__main__':
    v=np.linspace(0,1,161);h=G(v,.4,.1);h=h*thr(v,h)*.9;A=mevo(v,h,0*v,0,0.)[0];B=evo(v,h)[0];print('m=0 against massless code, max difference K,h: %.1e %.1e'%(np.nanmax(abs(A[4]-B[4])),np.nanmax(abs(A[5]-B[5]))))
    with get_context('fork').Pool(int(sys.argv[2])) as p:
        for ms in (0,2,5,10,20):
            r=[q for q in p.imap(job,[(s,ms,201) for s in range(int(sys.argv[1]))]) if q];z=[q[1] for q in r if isinstance(q[1],dict)];print('\nm=%g pairs %d, midpoint not regular %d'%(ms,len(r),len(r)-len(z)))
            for n in z[0]: w=np.array([q[n] for q in z]);print('  %-18s worst -min/max %.1e, relative to increment %.1e, pairs above 1e-3: %d'%(n,np.nanmax(w[:,0]),np.nanmax(w[:,1]),(w[:,0]>1e-3).sum()),flush=True)
