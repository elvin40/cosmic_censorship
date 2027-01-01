"""Start field for the next solution: the central field h(t,0) from centerx.py (Fourier coefficients in the proper time at the center), then the march from the center (third/dn.py) with FFT.
HX (environment) is the half period H of the new solution. MESH (environment): state from which the element boundaries are computed. NDN, NT, THIN: points in time of the march, times of the output, use of every THIN-th line.
usage: seed.py out K ne k eps N q  states...   (consecutive solutions)"""
from solver import *; import time; sys.path[:0]=[D0+'/../third']; from scipy.interpolate import make_interp_spline as mis
def clock(s,h,H,n=4096):
    """log(|u|/r_C) on a uniform t grid"""
    g=np.arange(n+1)/n; hh=s.at(h,g); B=s.o.fields(hh)[2][:,0]; sp=mis(g*H,B*np.exp(-g*H),k=5).antiderivative(); I=sp(g*H); tot=I[-1]/(1-np.exp(-H)); return g,np.log(2*(tot-I))+g*H,hh[:,0]
def cen(f,K=128,n=4096):
    s,h,H=load(f); g,lz,v=clock(s,h,H); m=len(g)-1; tau=(g-lz/H)[:m]; q=np.concatenate([tau+j for j in (-2,-1,0,1,2)]); V=np.concatenate([v[:m]*(-1)**j for j in (-2,-1,0,1,2)]); G=np.arange(n)/n; y=mis(q,V,k=7)(G); w=np.pi*np.arange(1,2*K,2); return 2/n*np.exp(-1j*np.outer(w,G))@y,H
align=lambda c:c*np.exp(-1j*np.angle(c[0])*np.arange(1,2*len(c),2))
import start as ST
class FDN(ST.DN):
    """third/dn.py with derivative and filter in time by FFT instead of matrices (same formulas); permits many more points in time"""
    def __init__(s,*a,**k):
        super().__init__(*a,**k); n=s.nt; K=s.k; k2=K.copy(); k2[n//2]=0; s.e=np.exp(1j*np.pi*s.tau); fd=np.exp(-36*(np.abs(2*K+1)/(n+1))**16); fe=np.exp(-36*(np.abs(2*K)/n)**16); s.mat=(s.DE,s.Dd,s.F1)
        class Op:
            def __init__(o,m,odd): o.m,o.odd=m,odd
            def __matmul__(o,X):
                sh=(-1,)+(1,)*(X.ndim-1); m=o.m.reshape(sh); 
                if o.odd: e=s.e.reshape(sh); return np.real(e*np.fft.ifft(m*np.fft.fft(np.conj(e)*X,axis=0),axis=0))
                return np.real(np.fft.ifft(m*np.fft.fft(X,axis=0),axis=0))
        s.fast=(Op(2j*np.pi*k2,0),Op(1j*np.pi*(2*K+1),1)); s.fil=(Op(fe,0),Op(fd,1),Op(fd,1),Op(fe,0),Op(fe,0))
    def lines(s,c,H,w2max=220.,y2=1e-6):
        """w1: first line with 1-X/X_C<=ymatch; w2: first line with 1-X/X_C<=y2 (the first-order formula for X_C in 'cone' has an error of order y2^2; the value 3e-4 of third/dn.py is not reached at w=60 for long periods)"""
        w=np.r_[np.arange(.5,w2max,.5)]; X=np.array([Y[0,:,0] for Y in s.march(c[:,None],np.array([H]),list(w))]); y=(1-X/X[-1]).max(1)
        if not np.isfinite(y).all() or X.max()>1e8: raise FloatingPointError('no cone')
        return w[np.argmax(y<=s.ym)],w[np.argmax(y<=y2)]
    def march(s,c,H,ws,keep=0):
        """as in third/dn.py with the FFT operators; keep=k>0 stores X and h of every k-th line only (memory)"""
        DE,Dd=s.fast; old=s.DE,s.Dd; s.DE,s.Dd=DE,Dd; A=s.Od@c; co=s.center(A,H); p=lambda c,X:sum(z*X**i for i,z in enumerate(c)); X=0*A; n=8; dw=s.w0/n; f=lambda X:(s.DE@X)/H-X+p(co[3],X)
        for i in range(n): k1=f(X);k2=f(X+dw/2*k1);k3=f(X+dw/2*k2);k4=f(X+dw*k3);X=X+dw/6*(k1+2*k2+2*k3+k4)
        Y=np.array([X]+[p(z,X) for z in co]); w=s.w0; out=[]; hm=s.cfl*float(np.min(H))/(np.pi*s.nt); cnt=0
        for w1 in ws:
            while w<w1-1e-12:
                d=min(hm,.25*w,w1-w); k1=s.rhs(Y,H);k2=s.rhs(Y+d/2*k1,H);k3=s.rhs(Y+d/2*k2,H);k4=s.rhs(Y+d*k3,H); Y=Y+d/6*(k1+2*k2+2*k3+k4); w+=d; Y=np.array([g@y for g,y in zip(s.fil,Y)]); cnt+=1
                if keep and cnt%keep==0: out.append((w,Y[:2].copy()))
            if not keep: out.append(Y.copy())
        s.DE,s.Dd=old; return out
def sample(c,H,nt,xo,al=.5,ndn=768,thin=int(os.environ.get('THIN','1'))):
    """ladder/start.py, sample, evaluated directly at the nodes xo; returns t/H (nt) and h (nt,len(xo))"""
    K=len(c)//2; d=FDN(K,ndn,ymatch=.05,oC=14,w0=.002,cfl=.4); t0=time.time(); w1,w2=d.lines(c,H); Z=d.march(c[:,None],np.array([H]),[w2])[0]; n=d.nt; q=d.cone(Z[...,0],H); L=d.march(c[:,None],np.array([H]),[w1+1.],keep=thin); print('march %.0fs, %d lines used'%(time.time()-t0,len(L)),flush=True)
    lx=np.log(q['XC'])/H; F2=np.fft.fft(lx)/n; sg=np.arange(nt)/nt; T=sg.copy()
    for _ in range(100): T=T+.3*(sg-(T-(1-al)*np.real(np.exp(2j*np.pi*np.outer(T,d.k))@F2)))
    M2=np.exp(2j*np.pi*np.outer(T,d.k)); Mo=np.exp(1j*np.pi*np.outer(T,2*d.k+1)); E=np.exp(-1j*np.pi*d.tau); e2=lambda f:np.real(M2@(np.fft.fft(f)/n)); eo=lambda f:np.real(Mo@(np.fft.fft(f*E)/n))
    W=1-al*np.real(np.fft.ifft(2j*np.pi*np.fft.fftfreq(nt,1/nt)*np.fft.fft(e2(lx)))); XC=e2(q['XC']); X=np.real(M2@(np.fft.fft(np.array([l[1][0,:,0] for l in L]).T,axis=0)/n)).T/XC; h=np.real(Mo@(np.fft.fft(np.array([l[1][1,:,0] for l in L]).T*E[:,None],axis=0)/n)).T; h0=eo(d.Od@c); hC=np.array([eo(z) for z in q['h']]); kk=np.fft.fftfreq(nt,1/nt); w=np.fft.fft(W)/nt; k0=kk.copy(); k0[0]=1; g=w/(2j*np.pi*k0); g[0]=0; tt=np.arange(nt)/nt+np.real(np.fft.ifft(g)*nt)-np.real(g.sum()); o=np.zeros((nt,len(xo)))
    for i in range(nt):
        x=np.r_[0,X[:,i]]; y=np.r_[h0[i],h[:,i]]; j=x<.97; f=xo<.93; o[i,f]=mis(x[j],y[j],k=7)(xo[f]); yy=1-xo[~f]; o[i,~f]=sum(hC[k_][i]*yy**k_ for k_ in range(len(hC)))
    return tt,o
if __name__=='__main__':
    a=sys.argv; out,K=a[1],int(a[2]); ne,k=int(a[3]),int(a[4]); eps=float(a[5]); N,q=int(a[6]),int(a[7]); import centerx
    H=float(os.environ['HX']); c=centerx.predict([D0+'/st/'+f for f in a[8:]],H,K); print('P',2*H,'amplitudes',abs(c[:6]).round(4),'last %.1e'%abs(c[-1]),flush=True)
    if 'MESH' in os.environ: sm,hm=load(D0+'/st/'+os.environ['MESH'])[:2]; n=Sol(ne,k,eps,N,q,mesh(sm,hm,N),xmesh(sm,hm,ne,k,eps))
    else: n=Sol(ne,k,eps,N,q)
    t,h0=sample(np.r_[c.real,-c.imag],H,int(os.environ.get('NT','3000')),n.x,ndn=int(os.environ.get('NDN','768'))); f=mis(np.r_[t-1,t,t+1,t+2],np.vstack([-h0,h0,-h0,h0]),k=7,axis=0); h=f(n.sig()).reshape(N,q+1,n.nx)
    n.save(D0+'/st/'+out,h,H); c1,H1=cen(D0+'/st/'+out); print('center field of the start against the input, coefficients: %.1e'%abs(align(c1)[:20]-c[:20]).max()); R=max(abs(n.o.rhs(h[i][1:])*H*n.ds[i]-(lambda V:((V*n.c[:,None]**np.maximum(V-1,0))@np.linalg.inv(n.cc[:,None]**V)))(np.arange(q+1))@h[i]).max()/(H*n.ds[i]) for i in range(N)); print('start saved, residual of the equation %.1e'%R)
