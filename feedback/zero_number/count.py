"""Sign changes on (0,1] of several variables along the linearized flow. Backgrounds are read where they are stored.
One pass over the half period [0,H] gives the exact step maps; samples Q(t_i) are kept in memory; later half periods use products of the samples (the operator has period H).
usage: count.py name label(C|O) [number of half periods]      label C: b(t,1)=0; label O (center): b(t,0)=0.  names: s1B s2B .. d61B, loop3 loopb half (loops), k13. Output res/<name>_<label>.npz, logs by the caller. Skips finished cases."""
import os,sys; os.environ.setdefault('OMP_NUM_THREADS','3'); os.environ.setdefault('VECLIB_MAXIMUM_THREADS','3'); sys.dont_write_bytecode=True
D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D]
import numpy as np; from scipy.linalg import expm
g3=np.sqrt(3)/6; NS=120
G=dict(s1A=(200,12,12,.05),s1B=(240,16,14,.04),s2A=(300,24,12,.025),s2B=(400,34,14,.02),s3A=(380,28,12,.015),s3B=(500,36,14,.01),s4A=(560,34,12,.012),s4C=(700,40,14,.008),s5A=(800,44,12,.005),s5B=(1000,52,14,.003),d32A=(500,24,12,.03),d32B=(500,34,14,.03),**{k+'B':(400,34,14,.04) for k in ('d21','d31','d41','d51','d61')},**{k+'A':(300,24,12,.05) for k in ('d21','d31','d41','d51','d61')})
class BG:                                                          # fields at the samples, step maps
    def __init__(b,nm,lab):
        b.nm,b.lab=nm,lab
        if nm in G:
            import state
            n,ne,k,eps=G[nm]; n=NS*int(np.ceil(n/NS)); c=state.St(nm if nm[:2]!='s1' else '../../center_tools/st/'+nm,n=n,ne=ne,k=k,eps=eps); b.o=c.s.o; b.H=c.H; b.n=n; b.at=c.at; b.hs=c.s.hs; b.rc=c.rc; b.rc[-1]=c.rc[0]
        elif nm=='k13':
            sys.path[:0]=[D+'/../ladder']; import full; from kern13 import selfsim
            x,th,a,B,sg=selfsim(1/3); hx=sg/x; P=np.polynomial.Chebyshev.fit(np.r_[0,x[:-5]],np.r_[hx[0],hx[:-5]],24,domain=[0,1]); b.o=full.S(9,20,14,.05,X1=1.); h=P.integ()(b.o.x); h=h-h[0]; b.H=3.; b.n=NS*2; b.at=lambda s:np.tile(h,(len(np.atleast_1d(s)),1)); b.hs=b.at(np.zeros(b.n+1)); b.rc=np.full(b.n+1,b.o.fields(h[None])[2][0,0])
        else:
            sys.path[:0]=[D+'/../domination']; import loops as L; D2=D+'/..'; ne,k,n=(4,18,480) if not nm.endswith('_f') else (6,18,960); nb=nm.replace('_f',''); g=L.Grid(ne,k,n)
            if nb=='half': q=None; f=lambda g:.5*g.h0
            elif nb=='loop3': q=np.load(D2+'/domination/data/loop3.npz')['p']; f=lambda g:g.h0+g.basis(q,28,12)
            elif nb=='loopb': q=np.load(D2+'/cone_from_equation/data/loopb_-1.npz')['p']; f=lambda g:g.h0+g.basis(q,14,12)
            def at(s): g.tm=np.atleast_1d(np.asarray(s,float)); return np.real(np.exp(1j*np.pi*np.outer(g.tm,L.kf))@L.cf)@L.Ch.chebvander(2*g.o.x-1,L.nx0-1).T if 0 else reset(g,s)
            def reset(g,s):
                g.tm=np.atleast_1d(np.asarray(s,float)); g.h0=np.real(np.exp(1j*np.pi*np.outer(g.tm,L.kf))@L.cf)@L.Ch.chebvander(2*g.o.x-1,L.nx0-1).T; return f(g)
            b.o=g.o; b.H=L.H; b.n=n; b.at=lambda s:reset(g,s); b.hs=b.at(np.arange(n+1)/n); b.rc=np.full(n+1,.3)
        o=b.o; b.x=o.x; b.nx=len(o.x); b.st=b.n//NS; b.th,Gg,b.B=o.fields(b.hs); b.a=Gg/b.B-1; b.ka=((b.B*b.th*o.xi)@o.I.T)/b.B; b.V=(b.B*(b.hs@o.D.T))+b.a*b.B*b.th*o.xi     # = h_t+x h_x if the field equation holds
        b.hx=b.hs@o.D.T
    def Mvec(b,h):                                                  # M[psi]=int_0^1 (1+a) m dy/y as a row vector, V_op
        o=b.o; th,Gg,B=o.fields(h[None]); th,Gg,B=th[0],Gg[0],B[0]; a=Gg/B-1; Ga=o.I@((2*th*o.xi)[:,None]*(np.eye(b.nx)-o.A)); m=Ga-(o.A@(Gg[:,None]*Ga))/B[:,None]; return (o.I[-1]*(1+a)*o.xi)@m, B*(o.D@h)+(Gg-B)*th*o.xi
    def jac(b,h):
        J=b.o.rhs(h[None],True)[1][0]
        if b.lab=='O': r,V=b.Mvec(h); J=J+np.outer(V,r)
        return J
    def step(b,i):
        if b.nm=='k13' and hasattr(b,'E'): return b.E
        dt=b.H/b.n; h=b.at((i+np.array([.5-g3,.5+g3]))/b.n); p,q=b.jac(h[0]),b.jac(h[1]); b.E=expm(dt/2*(p+q)+np.sqrt(3)/12*dt*dt*(q@p-p@q)); return b.E
def variables(b,i,P):
    """columns P (nx, k) at step i -> dict name -> weighted values (nx,k); positive weights do not change the count"""
    o=b.o; x=b.x; xi=o.xi[:,None]; th,a,B,ka,V=(f[i][:,None] for f in (b.th,b.a,b.B,b.ka,b.V)); r=b.rc[i]; w=((x+r)*o.xi)[:,None]
    def base(P):
        tau=P-o.A@P; Ga=o.I@(2*th*tau*xi); g=(1+a)*B; m=Ga-(o.A@(g*Ga))/B; N=2*th*tau-a*m; kh=(o.I@(B*(tau-(1+a)*ka*m)*xi))/B; return tau,m,N,kh
    tau,m,N,kh=base(P); tV,mV,NV,_=base(V); R={'p':(x+r)[:,None]*(o.D@P),'tau':w*tau,'psi-psi(0)':w*(P-P[:1]),'m':w*w*m,'N':w*w*N,'dkappa':w*kh,'tau+dkappa':w*(tau+kh),'tau-dkappa':w*(tau-kh),'theta tau-kappa dkappa':w*w*(th*tau-ka*kh),'tau-theta m':w*(tau-th*m),'tau+theta m':w*(tau+th*m),'tau-kappa m':w*(tau-ka*m),'tau+kappa m':w*(tau+ka*m)}
    q=o.I[-1][:,None]; lT=((q*tV*tau).sum(0)/(q*tV*tV).sum())                                                                      # quotient functional 1: least squares of tau on tau[V], weight dx
    c=x<=min(3*r,1.); dl=np.gradient(np.log(np.maximum(x,1e-9)))*c; dl[0]=0; W=(dl*o.xi**2)[:,None]; lN=(W*NV*N).sum(0)/(W*NV*NV).sum()     # functional 2: N on N[V] in the core, weight dlog x/x^2
    for nm,l in (('T',lT),('N',lN)): Ph=P-V*l; t,mm,n,k=base(Ph); R.update({'p mod V('+nm+')':(x+r)[:,None]*(o.D@Ph),'tau mod V('+nm+')':w*t,'m mod V('+nm+')':w*w*mm,'N mod V('+nm+')':w*w*n})
    return R
TOL=(1e-2,1e-3,1e-4,1e-6)
def zeros(f,x,tol):
    k=abs(f)>tol*abs(f).max(); g,y=f[k],x[k]; j=np.where(g[1:]*g[:-1]<0)[0]; return np.sqrt(y[j]*y[j+1]),np.sign(g[0]),np.sign(g[-1])
def data(b,i,modes):
    x=b.x; e=b.rc[0]; y=np.arcsinh(x/e); Y=y[-1]; s=y/Y; I=b.o.I; rg=np.random.default_rng(7); L=[]; add=lambda k,p:L.append((k,I@(p/np.sqrt(x*x+e*e)*e)))       # p per unit of y
    for j in range(10): add('smooth%d'%j,np.cos(np.pi*np.outer(s,np.arange(6)))@rg.normal(size=6))
    for j in range(8): add('rough%d'%j,np.cos(np.pi*np.outer(s,np.arange(24)))@rg.normal(size=24))
    for j,c in enumerate((.12,.25,.4,.55,.7,.85,.95)): add('bump%.2f'%c,np.exp(-((y-c*Y)/.1)**2))
    add('p=1',np.ones_like(x)*np.sqrt(x*x+e*e)/e); add('p=1/r',np.ones_like(x))
    for k,v in modes.items(): L.append((k,v))
    v=modes['mode1']; u=lambda f:(f-f[0])/abs(f-f[0]).max()
    for q in (.1,.01): L+= [('mode1+%g*%s'%(q,L[j][0]),u(v)+q*u(L[j][1])) for j in (0,1,10,11,20,22,23)]
    L+= [('V',b.V[i]),('x h_x',x*b.hx[i]),('E2',x*b.hx[i]-b.rc[i]*b.V[i]/b.B[i,0])]
    return [k for k,_ in L],np.array([f-f[0] for _,f in L]).T
def main(nm,lab,NH=3):
    f=D+'/res/%s_%s.npz'%(nm,lab)
    if os.path.exists(f): return print('done',f)
    b=BG(nm,lab); n,st,nx=b.n,b.st,b.nx; Q=np.zeros((NS+1,nx,nx)); Q[0]=np.eye(nx); M=np.eye(nx); C=np.eye(nx); C[:,0]-=1       # C removes the constant
    import time; t0=time.time()
    for i in range(n):
        M=C@(b.step(i)@M)
        if (i+1)%st==0: Q[(i+1)//st]=M
    w,R=np.linalg.eig(Q[-1][1:,1:]); od=np.argsort(-abs(w)); w=w[od]; R=R[:,od]; print(nm,lab,'nx %d n %d H %.4f'%(nx,n,b.H),'rates',np.round(np.log(abs(w[:6]))/b.H,3),'multipliers of the first two',np.round(w[:2],3),'time %.0fs'%(time.time()-t0),flush=True)
    ev=[np.r_[0,(R[:,j].real if abs(R[:,j].real).max()>1e-9 else R[:,j].imag)] for j in range(4)]
    ph=[0,NS//4,NS//2,3*NS//4]; Z={}; names=None; out=[]
    # periodic solutions: count over one half period
    per={'mode1':ev[0],'V':b.V[0],'x h_x':b.x*b.hx[0]}
    if lab=='O': per['E2']=b.x*b.hx[0]-b.rc[0]*b.V[0]/b.B[0,0]
    X0=.02*b.rc.min(); keep=b.x>X0; xx=b.x[keep]
    print('  counts over one half period (range at tolerances 1e-2,1e-3,1e-4); a solution that is periodic up to a factor and has a non-constant count violates monotonicity')
    PZ={}
    for k in ('mode1','V'):
        zz={}
        for j in range(NS+1):
            i=j*st; P=(Q[j]@per[k])[:,None] if k=='mode1' else b.V[i][:,None]
            for v,g in variables(b,i,P).items():
                if k=='V' and 'mod V' in v: continue
                zz.setdefault(v,[]).append([len(zeros(g[keep,0],xx,t)[0]) for t in TOL[:3]])
        PZ[k]={v:np.array(q) for v,q in zz.items()}; print('  ',k,'; '.join('%s %s'%(v,','.join('%d-%d'%(q[:,t].min(),q[:,t].max()) for t in range(3))) for v,q in PZ[k].items()),flush=True)
    rec=[]                                                                                                     # rows: phase, datum, variable -> counts (4 tolerances) per sample; births
    for p0 in ph:
        T0=np.linalg.solve(Q[p0][1:,1:],np.eye(nx-1)) if 0 else None
        md={'mode%d'%(j+1):Q[p0]@ev[j] for j in range(3)}; nms,P=data(b,p0*st,md); names=nms
        S=[(p0,P/abs(P).max(0))]; Mx=P/abs(P).max(0)
        for i in range(p0*st,n):                                                                                # first partial half period
            Mx=C@(b.step(i)@Mx)
            if (i+1)%st==0: Mx=Mx/abs(Mx).max(0); S.append(((i+1)//st,Mx))
        for h in range(NH-1):
            for j in range(1,NS+1): Y=Q[j]@Mx; S.append((j+NS*(h+1),Y/abs(Y).max(0)))
            Mx=S[-1][1]
        cnt={}; info={}
        for T,Y in S:
            j=(T-1)%NS+1 if T else 0
            for v,g in variables(b,j*st,Y).items(): cnt.setdefault(v,[]).append([[len(zeros(g[keep,q],xx,t)[0]) for t in TOL] for q in range(Y.shape[1])]); info.setdefault(v,[]).append([zeros(g[keep,q],xx,1e-6) for q in range(Y.shape[1])])
        Ts=np.array([T for T,_ in S])
        for v in cnt:
            c=np.array(cnt[v])                                                                                  # (time, datum, tol)
            for q,dn in enumerate(nms):
                lo=np.minimum.accumulate(c[:,q,3]); r=[]
                for t in range(3): bad=np.where(c[1:,q,t]>lo[:-1])[0]; r.append(bad[0]+1 if len(bad) else -1)
                x0=where=np.nan; tb=-1
                if r[1]>=0:                                                                                     # birth: last sample before r[1] with the running minimum, next one
                    k0=np.where(c[:r[1],q,3]==lo[r[1]-1])[0][-1]; tb=k0+1; z0,a0,e0=info[v][k0][q]; z1,a1,e1=info[v][tb][q]
                    if a0!=a1 and e0==e1: where=0; x0=z1[0] if len(z1) else np.nan
                    elif e0!=e1 and a0==a1: where=1; x0=z1[-1] if len(z1) else np.nan
                    elif a0!=a1 and e0!=e1: where=3
                    else: where=2; d=np.array([abs(np.log(z0/z)).min() if len(z0) else 9 for z in z1]); x0=z1[d.argmax()]
                rec.append((p0,q,list(cnt).index(v),*r,tb,Ts[tb] if tb>=0 else -1,where,x0,c[0,q,3],c[:,q,1].max(),c[-1,q,1]))
        print('  start phase %.2f H done, %.0fs'%(p0/NS,time.time()-t0),flush=True); vs=list(cnt)
    xf=[]                                                                                                       # outermost zero of theta, share of the zone theta^2<mu
    for j in range(NS+1): z=zeros(b.th[j*st][keep]/xx,xx,1e-6)[0]; xf.append(z[-1] if len(z) else np.nan)
    np.savez(f,rec=np.array(rec,float),vs=vs,names=names,xf=xf,rc=b.rc[::st],H=b.H,thC=b.th[::st,-1],rates=np.log(abs(w[:6]))/b.H,PZ1=np.array([PZ['mode1'][v] for v in vs]),PZV=np.array([PZ['V'][v] for v in vs if 'mod V' not in v]))
if __name__=='__main__': main(sys.argv[1],sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 3)
