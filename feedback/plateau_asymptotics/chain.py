"""Cone chain with axes and weights given by formulas. exit cone (axis h_x, weight w_x, gamma GX) at tau_x-H -> formula cones at nodes ka..ke (stride st) -> passage -> exit cone.
axis: L = functional form L0 (F2), L1 (local), R = R1 (local direct form), b,v = flow solutions (reference). weight: E (explicit power, weight I), F = L0/R1 smoothed, with factor (1-x) and floor, II (flow pair).
prints gamma after conversion, smallest, at tau_e, threshold of the passage, gamma at the exit. usage: chain.py tau_e m names ; env ST, AXW (pairs axis:weight), GX, SA (intrinsic start time)"""
from pa_forms import *; from moving import wE,Aof
SA=float(os.environ.get('SA',.8)); STR=[int(q) for q in os.environ.get('ST','2,4,8,16').split(',')]; AXW=[q.split(':') for q in os.environ.get('AXW','L:E,R:E,b:E,L:F,R:F,b:F,b:II').split(',')]
if os.environ.get('EXC'):                     # additional data near C: splines in log(1-x+.002), and narrow cells
    import quad; sp0=quad.splines
    NE=int(os.environ.get('NE',24))
    def sp(b,m,e,deg=3): u=-np.log(1-b.x+float(os.environ['EXC'])); u=(u-u[0])/(u[-1]-u[0]); t=np.r_[[0]*3,np.linspace(0,1,NE-2),[1]*3]; B=np.nan_to_num(BSpline(t,np.eye(NE),3)(np.minimum(u,1-1e-13))); return np.hstack([sp0(b,m,e),B[:,NE//4:]])
    quad.splines=sp
LF=os.environ.get('LF','L2')
def fw(b,f,o,A):
    """formula weight L0/R0"""
    X=b.x/f['rc']; c=np.maximum(1-b.x,0); cs=X**2/(1+X**2)*c; l=np.maximum(o[LF],0)/np.maximum(X**2/(1+X*X),1e-300)*(X>0); r=np.maximum(o['R1'],0); g=sm(b,f,l,.15)/np.maximum(sm(b,f,r,.15),1e-300); g=cs*np.where(X<.1,np.interp(.1,X,g),g); i1=np.argmin(abs(X-1)); p=wE(b,f,4.); return g/g[i1]+FL*p/p[i1]
def run(nm,te,m,Lc):
    # te<0: time; te>0: last node at which the front (zero of theta) is at X>=te
    h=Hp(nm,K); F=Forms(h,Lc); s=F.s; b=h.b; R=h.R; ka=s.k0+int(np.searchsorted(s.S,SA)); ke=int(np.argmin(abs(h.tau-te))) if te<0 else max(k for k in range(s.k1+1) if zero(b,h.F[k])/h.F[k]['rc']>=te); A0=2; AA=[]
    for k in range(K+1): A0=max(A0,min(Aof(h.F[k]),8)) if k else 2; AA.append(A0)
    Fx0=Fr(R,0,(2.,-2.,1.),f=h.F[0]); Fx=Fr(R,K,(2.,-2.,1.),f=h.F[K]); fr={}
    def frame(k,w):
        if (k,w) not in fr: f=h.F[k]; fr[k,w]=Fw(b,f,wE(b,f,AA[k]) if w=='E' else fw(b,f,F.at(k),AA[k]) if w=='F' else weight_e(b,f,'rv',h.B[k],dict(v=h.v[k])))
        return fr[k,w]
    def ax(a,k,G):
        o=F.at(k); d={'L':lambda:b.Q*o['L2'],'L1':lambda:b.Q*o['L1'],'b':lambda:h.B[k]}; 
        if a in d: return un(G.pr(np.where(G.r>0,d[a]()/np.where(G.r>0,G.r,1),0)))
        return un(G.pr(G.r*(o['R1'] if a=='R' else h.v[k])))
    def prod(a,c):
        S=np.eye(b.N)
        for k in range(a,c): S=h.S[k]@S
        return S
    St=prod(0,ka); Sp=prod(ke,K); base=2; fine={k:prod(k,min(k+base,ke)) for k in range(ka,ke,base)}
    for a,w in AXW:
        for st in STR:
            ks=list(range(ka,ke,st))+[ke]; 
            if len(ks)>2 and ks[-1]-ks[-2]<st/2: ks.pop(-2)
            y=nxt(*pieces(R,Fx0,frame(ka,w),St,m,None,ax(a,ka,frame(ka,w))),GX)[0]; y=y if y<0 else -99; Y=[y]
            for k,k2 in zip(ks[:-1],ks[1:]):
                if y<-7: break
                S=np.eye(b.N)
                for q in range(k,k2,base): S=fine[q]@S
                y=nxt(*pieces(R,frame(k,w),frame(k2,w),S,m,ax(a,k,frame(k,w)),ax(a,k2,frame(k2,w))),np.exp(y))[0]; y=y if y<0 else -99; Y.append(y)
            if y>-7:
                pc=pieces(R,frame(ke,w),Fx,Sp,m,ax(a,ke,frame(ke,w)),None); z=nxt(*pc,np.exp(y))[0]; z=z if z<0 else -99; lo,hi=1e-4,.99
                for _ in range(16):
                    g=(lo*hi)**.5
                    if nxt(*pc,g)[0]>np.log(GX): hi=g
                    else: lo=g
                u=np.log(.4); um=u
                for k,k2 in zip(ks[:-1],ks[1:]):
                    S=np.eye(b.N)
                    for q in range(k,k2,base): S=fine[q]@S
                    u=min(nxt(*pieces(R,frame(k,w),frame(k2,w),S,m,ax(a,k,frame(k,w)),ax(a,k2,frame(k2,w))),np.exp(u))[0],-1e-9); um=min(um,u)
                c0=np.exp(u); u=nxt(*pieces(R,frame(ke,w),frame(ka,w),St@Sp,m,ax(a,ke,frame(ke,w)),ax(a,ka,frame(ka,w))),c0)[0]; cyc=' | cycle .40>%.3f>%.3f (min %.3f)'%(c0,np.exp(u),np.exp(um))
                t='at tau_e %.3f, threshold %.3f, exit %.3f'%(np.exp(y),hi,np.exp(z))+cyc
            else: t='lost at tau %.2f'%h.tau[ks[len(Y)-1]]
            Y=np.exp(Y); print('%s axis %-2s weight %-2s stride %2d (%2d steps, tau %.2f..%.2f): first %.3f min %.3f %s | %s'%(nm,a,w,st,len(ks)-1,h.tau[ka],h.tau[ke],Y[0],Y.min(),t,' '.join('%.2f'%q for q in Y[::max(1,len(Y)//10)])),flush=True)
if __name__=='__main__':
    Lc=Loc()
    for nm in sys.argv[3:]: run(nm,float(sys.argv[1]),int(sys.argv[2]),Lc)
