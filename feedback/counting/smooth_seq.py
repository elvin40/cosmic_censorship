"""Smooth self-similar interiors, one zero K_n of C(K) per interval kappa in (n,n+1), and their full spectrum.
Multiprecision Taylor steps. Mode X=e^{lam s}Y(t), Y analytic: Y_xx+(2+2a)Y_x = lam(2Y_x+2aY), x=xi, a=G_xi/G, d_xi=-2q t d_t. Polynomials in t on Gauss nodes (generalized eigenproblem, linear in lam)."""
import mpmath as mp, sys, json, time
from multiprocessing import Pool
mp.mp.dps=60
def conv(x,y,n): return mp.fdot(x[:n+1],y[n::-1])
def step(w0,p0,K,M):
    kap=K/(1-K);a=1/K;w=[w0];p=[p0];w2=[];pw=[];pw2=[];pw3=[];pp=[]
    for n in range(M):
        w2.append(conv(w,w,n));pw.append(conv(p,w,n));pw2.append(conv(pw,w,n));pw3.append(conv(pw2,w,n));pp.append(conv(p,p,n))
        w.append((kap*((1 if n==0 else 0)-w[n])+a*pw3[n]+2*pw2[n]-pw[n])/(n+1)); p.append((-p[n]-pp[n]-2*conv(p,pw,n)-a*conv(p,pw2,n))/(n+1))
    return w,p
def center(K,M):
    kap=K/(1-K);a=1/K;w=[mp.mpf(0)];P=[mp.mpf(1)]          # see review_smooth_case/cscan2.py; linear solve written out
    for n in range(1,M):
        def res(wn,Pn):
            W=w+[wn];Q=P+[Pn];Pw=[conv(Q,W,i) for i in range(n+1)];Pw2=[conv(Pw,W,i) for i in range(n+1)]
            return n*W[n]-(n-1)*W[n-1]-kap*((1 if n==1 else 0)-W[n-1])-a*conv(Pw2,W,n)-2*Pw2[n]+Pw[n],(n-1)*Q[n]-(n-2)*Q[n-1]+Q[n-1]+conv(Q,Q,n)+2*conv(Q,Pw,n)+a*conv(Q,Pw2,n)
        z=mp.mpf(0);o=mp.mpf(1);r0=res(z,z);r1=res(o,z);r2=res(z,o); A=r1[0]-r0[0];B=r2[0]-r0[0];C=r1[1]-r0[1];D=r2[1]-r0[1];d=A*D-B*C
        w.append((-r0[0]*D+B*r0[1])/d);P.append((-A*r0[1]+C*r0[0])/d)
    return w,P
def orbit(K,ls,M=40):                                         # values (w,p) at increasing l, starting from the center series at x0
    K=mp.mpf(K);kap=K/(1-K);x0=mp.mpf(1)/(20*(1+kap)); cw,cP=center(K,45); out=[]
    ev=lambda x:(mp.polyval(cw[::-1],x),mp.polyval(cP[::-1],x)/x)
    l=-mp.log(1-x0);w,p=ev(x0)
    for L in ls:
        if L<=l: out.append(ev(1-mp.exp(-L)) if L<=-mp.log(1-x0) else None); continue
        while l<L:
            h=min(mp.mpf('.25')/(1+p+kap/2),L-l); a,b=step(w,p,K,M); w=mp.polyval(a[::-1],h);p=mp.polyval(b[::-1],h);l+=h
        out.append((w,p))
    return out
def curve(K,M):
    kap=K/(1-K);a=1/K;A=[mp.mpf(1)];w2=[];G=[]
    for n in range(1,M):
        A.append(mp.mpf(0)); w2.append(conv(A,A,n-1)); G.append((1 if n==1 else 0)+2*A[n-1]+a*w2[n-1])
        A[n]=(conv(A,[a*x for x in w2],n-1)+2*w2[n-1]-A[n-1]+mp.fsum(i*A[i]*G[n-1-i] for i in range(1,n)))/(kap-n)
    return A
def Cc(K,L=None):                                             # w - analytic curve at l=L; sign = sign of C
    K=mp.mpf(K);n=int(mp.floor(K/(1-K))); w,p=orbit(K,[mp.mpf(L or 5)])[0]; A=curve(K,70); return (w-mp.polyval(A[::-1],p))/p**(K/(1-K)),abs(A[-1]*p**69)
def zero(n):
    f=lambda ka:Cc(ka/(1+ka))[0]; a,b=mp.mpf(n)+mp.mpf('.05'),mp.mpf(n)+mp.mpf('.6'); fa,fb=f(a),f(b)
    if fa*fb>0: return n,None
    for _ in range(3):
        m=(a+b)/2;fm=f(m)
        if fm*fa>0:a,fa=m,fm
        else:b,fb=m,fm
    r=mp.findroot(f,(a,b),solver='anderson',tol=1e-45,maxsteps=40,verify=False); return n,r/(1+r)
def spectrum(a):
    n,K,N=a; K=mp.mpf(K);q=1-K; t=[(1-mp.cos(mp.pi*(2*j+1)/(2*N)))/2 for j in range(N)]; o=orbit(K,[-mp.log(x) for x in t[::-1]])[::-1]
    M0=mp.matrix(N,N);M1=mp.matrix(N,N)
    for i in range(N):
        w,p=o[i];Q=1+2*w+w*w/K;dp=-p-p*p*Q;dw=K/q*(1-w)+p*w*(w*w/K+2*w-1);S=w*(1+2*q*p)-K;al=2*q*(p+(dw*(1+2*q*p)+2*q*w*dp)/S-dw/(w+K)); ti=t[i]; xx=1-ti
        y=2*ti-1;T=[mp.mpf(1),y];D=[mp.mpf(0),mp.mpf(2)];E=[mp.mpf(0)]*2
        for j in range(2,N): T.append(2*y*T[-1]-T[-2]);D.append(4*T[j-1]+2*y*D[j-1]-D[j-2]);E.append(8*D[j-1]+2*y*E[j-1]-E[j-2])
        for j in range(N):
            Y1=-2*q*D[j]; Y2=4*q*q*(D[j]+ti*E[j])                 # Y_xi/t, Y_xixi/t
            M0[i,j]=xx*(Y2+(2+2*al)*Y1); M1[i,j]=xx*(2*Y1+2*al/ti*T[j])
    ev=mp.eig(mp.inverse(M1)*M0,left=False,right=False); ev=[complex(z) for z in ev]; return n,N,sorted([z for z in ev if z.real>-.2 and abs(z)<30],key=lambda z:-z.real)
def signs(a):
    n,K=a;K=mp.mpf(K);q=1-K;ls=[mp.mpf(10)**(-3+mp.mpf(i)*4/700) for i in range(701)]; o=orbit(K,ls); h=[K+w+w*(w*w/K+2*w-1)+K/q*(1-w)/p for w,p in o]; fl=[2*q*p*w*2+0 for w,p in o]
    ch=[float(1-mp.exp(-ls[i])) for i in range(700) if h[i]*h[i+1]<0]; S=[w*(1+2*q*p)-K for w,p in o]; return n,len(ch),[round(c,4) for c in ch],int(mp.sign(h[-1])),min(S)>0,float(h[-1]),float((1+K)*(1-2*K*K)/(K*(1-2*K)))
if __name__=='__main__':
    t0=time.time(); ns=range(0,int(sys.argv[1])+1)
    with Pool(9) as P:
        Z=dict(P.imap_unordered(zero,ns,1)); print('zeros',{n:(mp.nstr(k,14) if k else None) for n,k in sorted(Z.items())},'%.0fs'%(time.time()-t0),flush=True)
        json.dump({n:mp.nstr(k,50) for n,k in Z.items() if k},open('smooth_zeros.json','w'))
        J=[(n,mp.nstr(k,50)) for n,k in sorted(Z.items()) if k]; sg={r[0]:r[1:] for r in P.imap(signs,J)}
        for n in sg: print(n,'sign changes of d_u h, t-distance x=1-t:',sg[n],flush=True)
        for r in P.imap(spectrum,[(n,k,N) for n,k in J for N in (int(sys.argv[2]),int(sys.argv[3]))]):
            print('n %d N %d'%r[:2],' '.join('%.5f'%z.real if abs(z.imag)<1e-8 else '%.4f%+.4fi'%(z.real,z.imag) for z in r[2]),'%.0fs'%(time.time()-t0),flush=True)
