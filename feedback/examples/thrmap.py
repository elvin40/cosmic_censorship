"""Threshold data from a 3-parameter family phi(r)=A*(c1 f1+c2 f2+c3 f3), c on the unit sphere. For each direction: smallest A that collapses, by bisection; then the echo phase of the
threshold solution: q=-log(u*-u_k) mod P0 at the maxima of h(center). q is odd: q(-c)=q(c)+P0/2. Borsuk-Ulam: no continuous odd map S^2->S^1, so q must fail somewhere: defects = candidate other threshold objects.
Evolution: ingoing rays, dr/du=-gb/2, dh/du=(g-gb)(h-phi)/(2r) along a ray, second order, rays lost at the center, regrid when half are lost."""
import numpy as np, numba as nb
P0=3.445452402
@nb.njit(cache=True,error_model='numpy')
def geom(r,h,n,phi,g,gb):
    h0=h[0]+(h[0]-h[1])*r[0]/(r[1]-r[0]); I=0.;L=0.;J=0.;rp=0.;hp=h0;qp=0.;gp=1.; mm=0.
    for i in range(n):
        d=r[i]-rp; I+=d*(h[i]+hp)/2; phi[i]=I/r[i]; t=h[i]-phi[i]; q=t*t/r[i]; L+=d*(q+qp)/2; g[i]=np.exp(L); J+=d*(g[i]+gp)/2; gb[i]=J/r[i]; m=1-gb[i]/g[i]; mm=max(mm,m); rp=r[i];hp=h[i];qp=q;gp=g[i]
    return h0,mm
@nb.njit(cache=True,error_model='numpy')
def cubic(r,h,n,R,N):
    H=np.empty(N); j=0
    for i in range(N):
        while j<n-2 and r[j+1]<R[i]: j+=1
        k=min(max(j-1,0),n-4); s=0.
        for a in range(k,k+4):
            w=1.
            for b in range(k,k+4):
                if b!=a: w*=(R[i]-r[b])/(r[a]-r[b])
            s+=w*h[a]
        H[i]=s
    return H
@nb.njit(cache=True,error_model='numpy')
def evolve(r,h,rmin,mth,stop):
    """returns code (1 collapse, 0 dispersal), u_end, arrays u,h0,mm at the center; snapshots only through the final state"""
    N=len(r); r=r.copy();h=h.copy(); n=N; u=0.; U=np.empty(200000);C=np.empty(200000);M=np.empty(200000);k=0; ph=np.empty(N);g=np.empty(N);gb=np.empty(N);p2=np.empty(N);g2=np.empty(N);b2=np.empty(N);r2=np.empty(N);h2=np.empty(N); pk=0.
    while True:
        h0,mm=geom(r,h,n,ph,g,gb); U[k]=u;C[k]=h0;M[k]=mm;k+=1; pk=max(pk,mm)
        if not mm<mth: return 1,u,U[:k],C[:k],M[:k],r[:n],h[:n]
        if r[n-1]<rmin or k>=199999 or (pk>.3 and mm<.03) or u>stop: return 0,u,U[:k],C[:k],M[:k],r[:n],h[:n]
        du=2*r[0]/((1+gb[0])/2)
        if n>1: du=min(du,2*(r[1]-r[0])*3)
        drop=False
        for i in range(n):
            r2[i]=r[i]-du*gb[i]/2; h2[i]=h[i]+du*(g[i]-gb[i])*(h[i]-ph[i])/(2*r[i])
        s=1 if r2[0]<=.35*(r[1]-r[0]) else 0
        geom(r2[s:],h2[s:],n-s,p2,g2,b2)
        for i in range(s,n):
            a=r2[i]; k2=(g2[i-s]-b2[i-s])*(h2[i]-p2[i-s])/(2*a); h2[i]=h[i]+du/2*((g[i]-gb[i])*(h[i]-ph[i])/(2*r[i])+k2); r2[i]=r[i]-du*(gb[i]+b2[i-s])/4
        n-=s
        for i in range(n): r[i]=r2[i+s];h[i]=h2[i+s]
        u+=du
        if n<N//2:
            R=np.arange(1,N+1)*(r[n-1]/N); H=cubic(r,h,n,R,N); r[:]=R;h[:]=H;n=N
def data(c,A,r):                                 # h=(r phi)_r
    e=np.exp(-r*r/2); f=[e,(r*r-1.5)*e*.8,(r**4/2-2.5*r*r+15/8)*e*.6]; d=[-r*e,.8*e*(2*r-r*(r*r-1.5)),.6*e*(2*r**3-5*r-r*(r**4/2-2.5*r*r+15/8))]; return A*sum(ci*(a+r*b) for ci,a,b in zip(c,f,d))
def crit(c,N=400,Rm=8.,tols=(1e-4,1e-6,1e-9,1e-14),mar=(.2,.05,.012),br=None,A0=.05,fac=1.08):
    """threshold amplitude (first collapse when A grows) and center history. Each stage: bisect, take u* near the collapse time of the upper run, restrict the outer ray to one that arrives shortly after u*."""
    run=lambda A,R,N=N:evolve(np.arange(1,N+1)*R/N,data(c,A,np.arange(1,N+1)*R/N),1e-9,.9,1e9)
    R=Rm; A=A0
    if br is None:
        while run(A,R)[0]==0:
            A*=fac
            if A>80: return None
        lo,hi=A/fac,A
    else: lo,hi=br
    for st,t in enumerate(tols):
        if st:                                         # the discretization changed: find a bracket again near the old one
            w=2*hi*tols[st-1]
            while run(lo,R)[0]!=0 and w<.05*hi: lo-=w;w*=1.6
            w=2*hi*tols[st-1]
            while run(hi,R)[0]!=1 and w<.05*hi: hi+=w;w*=1.6
            if w>=.05*hi: return dict(A=lo,R=R,o=o,us=us,stage=st)
        while hi-lo>t*hi:
            m=(lo+hi)/2
            if m<=lo or m>=hi: break
            if run(m,R)[0]: hi=m
            else: lo=m
        o=run(lo,R); us=run(hi,R)[1]
        if st<len(tols)-1:
            a,b=.02,Rm
            for _ in range(30):
                m=(a+b)/2; q=evolve(np.arange(1,241)*m/240,data(c,lo*(1-.002),np.arange(1,241)*m/240),m*1e-4,.97,1e9)
                if q[0]==0 and q[1]<us*(1+mar[st]): a=m
                else: b=m
            R=b
    e=extrema(o[2],o[3]); U=o[2][e]; V=o[3][e]; r=np.exp(-P0/2); tr=0; sp=9.  # sharpen u* with the geometric sequence of extrema (h(center) may carry a constant shift: use differences)
    for k in range(len(e)-3,-1,-1):
        d=np.diff(U[k:k+3]); v=np.abs(np.diff(V[k:k+3]))
        if .75<d[1]/d[0]/r<1.33 and (v>3.6).all() and (v<5.4).all(): us=U[k+2]+d[1]*r/(1-r); tr=k+3; sp=abs(np.log(d[1]/d[0]/r)); break
    z=[np.exp(2j*np.pi*(-np.log(us-U[k])+(0 if V[k]>V[k-1] else P0/2))/P0) for k in range(max(1,tr-3),len(e)) if U[k]<us and (tr==0 or k<tr)][-2:]
    q=float(np.angle(np.sum(z))/2/np.pi*P0%P0) if z else None
    return dict(A=lo,R=R,o=o,us=us,stage=9,q=q,sp=sp,tr=tr)
def extrema(U,C):
    """alternating extrema of h(center) with prominence .5"""
    E=[]; up=None; lo=hi=0
    for j in range(1,len(C)):
        if C[j]>C[hi]: hi=j
        if C[j]<C[lo]: lo=j
        if up is not False and C[j]<C[hi]-.5: E.append(hi); lo=j; up=False; hi=j
        elif up is not True and C[j]>C[lo]+.5: E.append(lo); hi=j; up=True; lo=j
    return E
if __name__=='__main__':
    import time,json,os,sys; from multiprocessing import Pool
    def J(c):
        t=time.time()
        try: q=crit(np.array(c,float),N=800,tols=(1e-13,))
        except Exception as x: return dict(c=list(c),err=repr(x)[:80])
        if q is None: return dict(c=list(c),err='no collapse')
        return dict(c=[float(x) for x in c],A=q['A'],us=float(q['us']),q=q.get('q'),sp=float(q.get('sp',9)),tr=q.get('tr'),stage=q['stage'],sec=time.time()-t)
    n=int(sys.argv[1]); fn='data/thrmap5.jsonl'; done={tuple(np.round(json.loads(l)['c'],6)) for l in open(fn)} if os.path.exists(fn) else set()
    pts=[]                                                          # hemisphere: Lambert disk grid, polar axis = first component
    for i in range(-n,n+1):
        for j in range(-n,n+1):
            x,y=np.array([i,j])/n*np.sqrt(2)
            if x*x+y*y<=2.05: r2=min(x*x+y*y,2.); z=1-r2/2; k=np.sqrt(max(0,1-r2/4))*np.sqrt(2); w=np.array([z,x*np.sqrt(1-r2/4),y*np.sqrt(1-r2/4)]); pts.append(tuple(np.round(w/np.linalg.norm(w),6)))
    pts=[p for p in dict.fromkeys(pts) if p not in done]
    import multiprocessing as mp
    with mp.get_context('fork').Pool(14) as P, open(fn,'a') as f:
        for r in P.imap_unordered(J,pts): f.write(json.dumps(r)+'\n'); f.flush()
