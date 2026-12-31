"""Linear perturbations with angular index l on the spherical echoing solutions 1, 2, 3 (Ric = 2 dphi dphi, D=4). Half-period map.
Bondi gauge, x=r/r_C, t=-log r_C, coordinate sg of ../second/two.py (sg=0 cone C, sg=1 center): lines sg=const are timelike for every solution.
Unknowns F, K: (x p)_x = x^l F, (x J)_x = x^l K. Equations (a)-(e) of ../../step4/STEP4.md 6.2 (checked there symbolically for all l).
kinds: test  = massless scalar test field ; axial = odd-parity gravitational waves (l>=2) ;
       polar = coupled scalar + even-parity metric (l>=2; l=1 without J, geodesic center; l=0 spherical, proper time at the center)
usage: near.py sol(1|2|3) M steps kind:l,kind:l,..."""
import sys,os,json,time
sys.dont_write_bytecode=True
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','VECLIB_MAXIMUM_THREADS'): os.environ.setdefault(k,'1')
HERE=os.path.dirname(os.path.abspath(__file__)); TH=HERE+'/../third'; sys.path.insert(0,TH)
import numpy as np, scipy.linalg as sl
from numpy.polynomial import chebyshev as Ch
from two import Two
FILES={1:TH+'/sol/thr_two.npz',2:TH+'/sol/second_K64.npz',3:TH+'/sol/P3a_K56.npz',30:TH+'/sol/P3a_K40.npz',20:TH+'/sol/second_K48.npz'}
def solver(n):
    """n+100 = solution n on the coordinate lines of altlines.py"""
    if n>100:
        s,u,W=solver(n-100); s.setlines(np.load(HERE+'/data/lines%d.npz'%(n-100))['ln'])
        if n==103: s.Xt=s.Xt/s.W[:,None]
        return s,u,W
    z=np.load(FILES[n])
    if 'mp' in z.files:
        from twom import loadm; s,u=loadm(FILES[n]); return s,u,s.W
    s=Two(int(z['K']),ln=z['ln'],xm=float(z['xm']) if 'xm' in z.files else .5); return s,z['u'],np.ones(s.nt)
def radau(M):                                             # sg nodes: include sg=0, exclude sg=1
    y=-np.cos(2*np.pi*np.arange(M)/(2*M-1)); return y,(1+y)/2
def background(n,M):
    """x, xs, xt/H, W, G, B, w=phi_x, m=B_x on (nt, M)"""
    fn=HERE+'/data/bg_%d_%d.npz'%(n,M)
    if os.path.exists(fn): z=np.load(fn); return {k:z[k] for k in z.files}
    s,u,W=solver(n); A,N,F,H=s.split(u); s.rtol=1e-12; y,sg=radau(M); x,xt,xs=[np.array([s.line(q)[i][:,0] for q in sg]).T for i in range(3)]
    out=np.zeros((4,s.nt,M)); cs=s.center(A[:,None],N[:,None],H); cc=s.cone(F[:,None],H)[:4]; pv=lambda c,X:sum(z[:,0]*X**i for i,z in enumerate(c))
    def put(i,Y): h,ph,G,B=Y[...,0]; out[:,:,i]=[G,B,(h-ph)/x[:,i],(G-B)/x[:,i]]
    cut=1-s.xm; q=1-sg; Lf=[i for i in range(M) if q[i]<cut][::-1]; Rt=[i for i in range(M) if q[i]>=cut]
    X0=s.line(1-s.x0)[0]; Y=np.array([sum(z*X0**i for i,z in enumerate(c)) for c in cs]); q0=s.x0
    for i in Lf:
        X=x[:,i]
        if q[i]<=s.x0:
            h,ph,G,B=cs; th=[a-b for a,b in zip(h,ph)]; mm=[a-b for a,b in zip(G,B)]; out[:,:,i]=[pv(G,X),pv(B,X),pv(th[1:],X),pv(mm[1:],X)]
        else: Y=s.march(Y,q0,q[i],H,log='c'); q0=q[i]; put(i,Y)
    Yl=s.march(Y,q0,cut,H,log='c')
    Y0=1-s.line(s.y0)[0]; Y=np.array([sum(z*Y0**i for i,z in enumerate(c)) for c in cc]); q0=1-s.y0
    for i in Rt:
        if sg[i]<=s.y0: put(i,np.array([pv(c,1-x[:,i])[:,None] for c in cc]))
        else: Y=s.march(Y,q0,q[i],H,log='C'); q0=q[i]; put(i,Y)
    Yr=s.march(Y,q0,cut,H,log='C'); mis=abs(Yl-Yr).max(); T=np.cos(np.outer(np.arccos(np.clip(y,-1,1)),np.arange(M))); tail=[abs(np.linalg.solve(T,o.T))[-4:].max()/abs(o).max() for o in out]
    a=out[0,:,0]/out[1,:,0]-1
    r=dict(H=float(np.real(H)),W=W,x=x,xs=xs,xt=xt/H,G=out[0],B=out[1],w=out[2],m=out[3],am=(a*W).mean(),phc=A)
    os.makedirs(HERE+'/data',exist_ok=True); np.savez(fn,**r); print('background',n,'M',M,'nt',s.nt,'P %.8f <a> %.7f mismatch %.1e'%(2*r['H'],r['am'],mis),'Chebyshev tails G,B,w,m',['%.0e'%q for q in tail],flush=True); return r
class Op:
    def __init__(s,n,M):
        s.b=b=background(n,M); s.M=M; y,s.sg=radau(M); V=Ch.chebvander(y,M-1); s.Vi=np.linalg.inv(V); s.Ds=V@np.r_[2*Ch.chebder(np.eye(M)),np.zeros((1,M))]@s.Vi; s.V=V; s.H=b['H']; s.nt=nt=len(b['W'])
        s.k=np.fft.fftfreq(nt,1/nt); s.k[abs(s.k)==nt/2]=0; t=np.arange(nt)/nt; s.f={k:np.fft.fft(b[k],axis=0)/nt for k in ('W','x','xs','xt','G','B','m')}; s.f['w']=np.fft.fft(b['w']*np.exp(-1j*np.pi*t)[:,None],axis=0)/nt
    def at(s,t):
        e=np.exp(2j*np.pi*s.k*t); q={k:np.real(e@v) for k,v in s.f.items() if k!='w'}; q['w']=np.real(np.exp(1j*np.pi*t)*(e@s.f['w'])); q['D']=s.Ds/q['xs'][:,None]; return q
    def A(s,q,kind,l):
        """matrix of d/dtau, tau = time in units of the half period"""
        M=s.M; I=np.eye(M); D=q['D']; x,G,B,w,m=[q[k][:,None] for k in 'xGBwm']; c=q['H']=s.H*q['W']; L=l*(l+1); sp=(q['B']-q['x']+q['xt'])[:,None]; sp[0]=0
        S=lambda n,R:np.linalg.solve(x*D+n*I,R); P=S(l+1,I); T=sp*D-l*I
        if kind=='test': return c*(T+l*B*(D@P)+m*(I-(1+L)*P))
        if kind=='axial': return c*(T+l*B*(D@P)+m*(I-(L-3)*P))
        wx=D@w; E=I-P; Z=np.zeros((M,M)); two=l>=2
        f=np.hstack([I,Z]) if two else I; P=np.hstack([P,Z]) if two else P; Bh=S(l+1,w*(f-P)) 
        R=x*(2*w*(f-P)-4*Bh+4*w*P)
        if two: k=np.hstack([Z,I]); J=S(l+1,k); R=R-(1-L/2)*(k-J)
        if l==0: Sv=2*G*x*Bh; U=0*Bh
        else:
            Q=S(l+2,R); U=S(l-1,G*Q) if two else x*S(1,G*Q/x); Sv=(2+L)*G*x*Bh-L/2*(4*U+G*Q)
            if two: Sv=Sv+L*(L-2)/4*G*J
        Vh=S(l+1,Sv); a1=T@f+l*B*(D@P)+m*(f-(1+L)*P)+w*Sv+Vh*(w+x*wx)+L*U*w
        if not two: return c*a1
        a2=T@k+(l*B*k-4*U-2*G*Q)/x+m*(k-J)+4*G*Bh
        return c*np.vstack([a1,a2])
def expmv(A):                                             # scaling and squaring, Taylor degree 8 is enough at norm <= 1/2 ... use scipy
    return sl.expm(A)
def halfmap(o,kind,l,steps,ck=None):
    """Magnus integrator of order 4, basis: Chebyshev values"""
    n=o.M*(2 if kind=='polar' and l>=2 else 1); Y=np.eye(n); i0=0; s3=np.sqrt(3)/6; dt=1/steps
    if ck and os.path.exists(ck): z=np.load(ck); Y,i0=z['Y'],int(z['i'])
    t0=time.time()
    for i in range(i0,steps):
        a,b=[o.A(o.at((i+.5+q)*dt),kind,l) for q in (-s3,s3)]; Y=expmv(dt/2*(a+b)+np.sqrt(3)/12*dt*dt*(b@a-a@b))@Y
        if ck and time.time()-t0>60: np.savez(ck,Y=Y,i=i+1); t0=time.time()
    if ck: np.savez(ck,Y=Y,i=steps)
    if kind=='polar': Y=Y.copy(); Y[:o.M]*=-1               # phi -> -phi after half a period
    return Y
def spectrum(o,Y,kind,l,nout=8):
    """eigenvalues; tail = size of the last quarter of the Chebyshev coefficients of the eigenvector (small = smooth at C and resolved)"""
    w,v=np.linalg.eig(Y); j=np.argsort(-abs(w)); out=[]
    for i in j[:60]:
        if np.imag(w[i])<-1e-12: continue
        c=abs(np.concatenate([o.Vi@q for q in np.split(v[:,i],len(v)//o.M)]).reshape(-1,o.M)); out.append((float(np.log(abs(w[i]))/o.H),float(abs(np.angle(w[i]))/np.pi),float(c[:,-o.M//4:].max()/c.max())))
    return out
if __name__=='__main__':
    n,M,st=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); o=Op(n,M)
    for q in sys.argv[4].split(','):
        kind,l=q.split(':'); l=int(l); t0=time.time(); tag='%d_%s%d_M%d_s%d'%(n,kind,l,M,st); fn=HERE+'/data/map_'+tag+'.npz'
        Y=halfmap(o,kind,l,st,fn); r=spectrum(o,Y,kind,l); json.dump(r,open(HERE+'/data/spec_'+tag+'.json','w'))
        print('sol',n,kind,'l',l,'M',M,'steps',st,'%.0fs'%(time.time()-t0),'rate(arg/pi;tail):',' '.join('%+.4f(%.3f;%.0e)'%z for z in r[:9]),'| smooth:',' '.join('%+.4f(%.3f)'%z[:2] for z in r if z[2]<1e-4),flush=True)
