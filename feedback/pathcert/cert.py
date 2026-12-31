"""Certificate for one box of s. args: center of the s-box, half width (both dyadic), l0, number of sub-intervals of s.
Stage A: approximate solution -> polynomials with integer coefficients (scale 2^-B) in z^2=e^{2i om U}, T_m(l), T_j(s); residuals computed exactly (fmpz) + tracked truncation; bounds on cells.
Stage B: errprop.propagate, then the tail lemma in ball arithmetic (arb). Result: json with the certified numbers."""
import sys,os,json,time,pickle,hashlib
import numpy as np
from flint import fmpz_poly,arb,ctx
from solve import *; from errprop import propagate,UP
ctx.prec=100; B=80; ONE=1<<B; HW=1/8; PW=.25; Nh=int(os.environ.get('NH','49')); Ln=18 if Nh<50 else 20; Sn=8; D=1/64; NU=160 if Nh<50 else 192; PADF=1e-12
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=HERE+'/out'
A_P=arb.pi()*2*OMd/OMn; A_HP=A_P/2
class Pl:                                                      # sum c[k,m,j] z^k w^m v^j, k=k0+2i, m=-L..L, j=-S..S; error function e: |e|<=e0, |d_l e|<=e1
    def __init__(s,k0,re,im,e0=0.,e1=0.): s.k0,s.re,s.im,s.e0,s.e1=k0,re,im,e0,e1
    def ks(s): return s.k0+2*np.arange(s.re.shape[0])
    def ab(s): return np.hypot(s.re.astype(float),s.im.astype(float))/ONE*(1+1e-14)
    def ms(s): L=s.re.shape[1]//2; return np.arange(-L,L+1.)
    def js(s): S=s.re.shape[2]//2; return np.arange(-S,S+1.)
    def n0(s): return s.ab().sum()*(1+1e-10)
    def n1(s): return (s.ab()*s.ms()[None,:,None]**2).sum()/HW*(1+1e-10)
    def nU(s): return (s.ab()*abs(s.ks())[:,None,None]).sum()*OM*(1+1e-10)
    def nS(s,ws): return (s.ab()*s.js()[None,None]**2).sum()/ws*(1+1e-10)
    def sup(s): return (s.n0()+s.e0)*(1+1e-10)
    def lin(a,b,sg=1):                                         # a+sg*b with different shapes
        k0=min(a.k0,b.k0); assert (a.k0-b.k0)%2==0; k1=max(a.ks()[-1],b.ks()[-1]); sh=((k1-k0)//2+1,max(a.re.shape[1],b.re.shape[1]),max(a.re.shape[2],b.re.shape[2])); o=[]
        for x,y in ((a.re,b.re),(a.im,b.im)):
            r=np.zeros(sh,dtype=object)
            for q,t,g in ((x,a.k0,1),(y,b.k0,sg)):
                i=(t-k0)//2; m=(sh[1]-q.shape[1])//2; j=(sh[2]-q.shape[2])//2; r[i:i+q.shape[0],m:m+q.shape[1],j:j+q.shape[2]]+=g*q
            o.append(r)
        return Pl(k0,*o,(a.e0+b.e0)*UP,(a.e1+b.e1)*UP)
    def __add__(a,b): return a.lin(b)
    def __sub__(a,b): return a.lin(b,-1)
    def __mul__(a,b):
        sa,sb=a.re.shape,b.re.shape; sh=tuple(x+y-1 for x,y in zip(sa,sb))
        def pack(x):
            r=np.zeros((x.shape[0],sh[1],sh[2]),dtype=object); r[:,:x.shape[1],:x.shape[2]]=x; return fmpz_poly(r.ravel().tolist())
        def un(p):
            l=p.coeffs(); n=sh[0]*sh[1]*sh[2]; r=np.zeros(n,dtype=object); r[:len(l)]=[int(v) for v in l]; return ((r+(ONE>>1))>>B).reshape(sh)
        ar,ai,br,bi=map(pack,(a.re,a.im,b.re,b.im)); x,y=ar*br,ai*bi; z=(ar+ai)*(br+bi); A0,A1,B0,B1=a.n0(),a.n1(),b.n0(),b.n1()
        r=Pl(a.k0+b.k0,un(x-y),un(z-x-y)); c=sh[0]*sh[1]*sh[2]*2./ONE; m2=(sh[1]//2)**2/HW                       # rounding
        r.e0=(A0*b.e0+B0*a.e0+a.e0*b.e0+c)*UP; r.e1=(A1*b.e0+A0*b.e1+a.e1*(B0+b.e0)+a.e0*(B1+b.e1)+c*m2)*UP; return r
    def tr(s,N=Nh+1,L=Ln+2,S=Sn):                              # truncate, dropped terms go to the error
        k=abs(s.ks())<=N; m=abs(s.ms())<=L; j=abs(s.js())<=S; w=s.ab(); keep=k[:,None,None]&m[None,:,None]&j[None,None]; d=np.where(keep,0,w)
        i=np.nonzero(k)[0]; f=lambda x:x[k][:,m][:,:,j]; return Pl(int(s.ks()[i[0]]),f(s.re),f(s.im),(s.e0+d.sum())*UP,(s.e1+(d*s.ms()[None,:,None]**2).sum()/HW)*UP)
    def dl(s):                                                 # exact; error of s must be 0
        assert s.e0==0; L=s.re.shape[1]//2; o=[]
        for x in (s.re,s.im):
            r=np.zeros_like(x); nx=np.zeros((x.shape[0],L+2,x.shape[2]),dtype=object)
            for m in range(L,0,-1): nx[:,m-1]=(nx[:,m+1] if m+1<=L else 0)+2*m*x[:,L+m]
            for m in range(L): r[:,L+m]=r[:,L-m]=nx[:,m]*int(1/HW)
            o.append(r)
        return Pl(s.k0,*o)
    def dU(s):
        assert s.e0==0; k=np.array([int(v) for v in s.ks()],dtype=object)[:,None,None]*OMn; f=lambda x:(k*x+OMd//2)//OMd; return Pl(s.k0,f(-s.im),f(s.re),s.re.size*2./ONE,s.re.size*2./ONE*(s.re.shape[1]//2)**2/HW)
    def end(s,w):                                              # value at l=end (w=+-1), arrays [k,j]
        sg=np.array([int(w)**abs(int(m)) for m in s.ms()],dtype=object)[None,:,None]; return (s.re*sg).sum(1),(s.im*sg).sum(1)
    def setstart(s,v):
        L=s.re.shape[1]//2; r=s.end(-1); s.re[:,L]+=v[0]-r[0]; s.im[:,L]+=v[1]-r[1]; return s
    def ev(s,U,x,sg):                                          # values [l,U] at fixed s-point, error < PADF*n0
        c=(s.re.astype(float)+1j*s.im.astype(float))/ONE; Tj=np.cos(s.js()*np.arccos(np.clip(sg,-1,1))); Tm=np.cos(np.outer(np.arccos(np.clip(x,-1,1)),s.ms())); E=np.exp(1j*OM*np.outer(s.ks(),U)); return np.real(Tm@(c@Tj).T@E)
TI=cheb(Ln)[2]; TS=cheb(Sn)[2]
def topoly(f,odd):                                             # f [s,l,U] -> Pl
    C=np.einsum('ai,bj,ijk->kba',TS,TI,np.fft.fft(f,axis=-1)/NU); k=np.arange(-Nh,Nh+1,2) if odd else np.arange(-Nh+1,Nh,2); C=C[k%NU]; C=(C+C[::-1].conj())/2
    re=np.zeros((len(k),2*Ln+1,2*Sn+1),dtype=object); im=re.copy(); q=lambda x:np.array([int(v) for v in np.rint(x*2.**(B-2)).ravel()],dtype=object).reshape(x.shape)
    for m in range(Ln+1):
        for j in range(Sn+1):
            g=(1 if m==0 else .5)*(1 if j==0 else .5); a,b=q(C[:,m,j].real*g),q(C[:,m,j].imag*g)
            for mm in {m,-m}:
                for jj in {j,-j}: re[:,Ln+mm,Sn+jj]=4*a; im[:,Ln+mm,Sn+jj]=4*b
    return Pl(int(k[0]),re,im)
def integrate(Q):
    L=Q.re.shape[1]//2; o=[]
    for x in (Q.re,Q.im):
        r=np.zeros((x.shape[0],2*L+3,x.shape[2]),dtype=object); g=lambda m:x[:,L+m] if m<=L else 0*x[:,0]
        for m in range(1,L+2): r[:,L+1+m]=r[:,L+1-m]=(g(m-1)-g(m+1))//int(2*m/HW)
        o.append(r)
    return Pl(Q.k0,*o)
def supphic():                                                 # certified sup of phi_c and of its derivative
    n=20000; r=[]
    for d in (0,1):
        L=float(sum(k**(d+1)*(abs(a)+abs(b)) for k,(a,b) in AB.items())*1e-4*OM**(d+1)*1.0001); h=P/n; U=(np.arange(n)+.5)*h
        v=sum((k*OM)**d*((a*np.cos(k*OM*U)+b*np.sin(k*OM*U)) if d==0 else (b*np.cos(k*OM*U)-a*np.sin(k*OM*U)))*1e-4 for k,(a,b) in AB.items()); r.append(float(abs(v).max()+L*h/2*1.0001+1e-10))
    return r
def stageA(sc,ws,L0,nsub,log=print,perturb=None):
    """sc,ws dyadic. returns list of dicts of cell bounds, one per sub-interval of s, and the polynomials on the last line"""
    ed=np.arange(0,L0+1e-9,PW); o=solve(sc+ws*cheb(Sn)[0],ed,Ln,NU,Nh); assert o is not None
    if perturb: perturb(o)
    sig=[(-1+(2*i+1)/nsub) for i in range(nsub)]; ds=ws/nsub; nc=int(np.ceil(HP/D+1e-9)); m=round(PW/D); Uc=(np.arange(nc)+.5)*D; xl=-1+2*np.arange(m)/m; xc=xl+1/m
    keys=('th','K','G','Q','QL','RL','h','ph','eh','eq','eph','eG','eK','jq','KL'); C=[{k:[] for k in keys} for _ in sig]; prev=None; info=[]
    ks=np.arange(-Nh,Nh+1,2); zo=lambda n:np.zeros((n,2*Sn+1),dtype=object); h0r,h0i=zo(len(ks)),zo(len(ks))
    Fr0=Fr=F
    for i,k in enumerate(ks):
        if abs(int(k)) in AB:
            a,b=AB[abs(int(k))]
            for j,q in ((0,Fr(sc)),(1,Fr(ws)/2),(-1,Fr(ws)/2)): h0r[i,Sn+j]=round(q*Fr0(a,20000)*ONE); h0i[i,Sn+j]=round((-1 if k>0 else 1)*q*Fr0(b,20000)*ONE)
    ne=len(range(-Nh+1,Nh,2)); half=zo(ne); half[ne//2,Sn]=ONE//2; st=dict(h=(h0r,h0i),ph=(h0r,h0i),nu=(half,zo(ne)),K=(zo(ne),zo(ne)),R=(zo(ne),zo(ne)))
    for pi,p in enumerate(o):
        t0=time.time(); f={k:topoly(p[k],k in('h','ph')) for k in ('h','ph','nu','K','Q')}; f['R']=integrate(f['Q'])
        for k in ('h','ph','nu','K','R'): f[k].setstart(st[k])
        h,ph,nu,K,R=[f[k] for k in ('h','ph','nu','K','R')]; Q=R.dl(); th=h-ph; KQ=K*Q; X=(R*K).tr(); G=nu+X
        eQ=(Q.dl()-Q.dU()+Q-KQ).sup(); eh=(h.dl()-h.dU()+K*th).sup(); eph=(R*ph.dl()-Q*th).sup(); env=(nu.dl()-KQ).sup()
        W=(th*th).tr(); q=(G*W).tr(); r=R*((KQ+KQ).tr()+(R*K.dl()).tr())-q*Q; eK=r.sup(); eK1=(r.n1()+r.e1)*UP; thl=th.dl()
        qs=Q.end(-1); ref=(half,zo(ne)) if pi==0 else st['Qe']; jn=float(np.hypot((qs[0]-ref[0]).astype(float),(qs[1]-ref[1]).astype(float)).sum()/ONE)*UP
        lip={}
        for nm,g in dict(th=th,K=K,G=Pl(G.k0,G.re,G.im),Q=Q,h=h,ph=ph,R=R).items():
            lipU,lipS=g.nU(),g.nS(ws); gl=Pl(g.k0,g.re,g.im).dl().n0(); lip[nm]=(lipU*D/2,gl*D/2,lipS*ds,g.n0()*PADF+(G.e0 if nm=='G' else 0.))
        for c,sg in zip(C,sig):
            up=lambda nm,g:(abs(g.ev(Uc,xc,sg))+sum(lip[nm]))*UP
            for nm,g in (('th',th),('K',K),('G',G),('Q',Q),('h',h),('ph',ph)): c[nm].append(up(nm,g))
            QL=(Q.ev(Uc,xc,sg)-sum(lip['Q']))*(1-1e-10); RL=(R.ev(Uc,xl,sg)-lip['R'][0]-lip['R'][2]-lip['R'][3])*(1-1e-10); GL=(G.ev(Uc,xc,sg)-sum(lip['G'])).min()*(1-1e-10)
            if QL.min()<=0 or GL<=0 or (pi and RL.min()<=0): return None
            c['KL'].append(np.maximum((K.ev(Uc,xc,sg)-sum(lip['K']))*(1-1e-10),0)); c['QL'].append(QL); c['RL'].append(np.maximum(RL,0)); one=np.ones(m); l=pi*PW+(np.arange(m)+1)*D; ek=np.full(m,eK) if pi else np.r_[eK1,np.minimum(eK,l[1:]*eK1)]
            rk=eK1/QL.min() if pi==0 else eK/RL.min(); c['eh']+=[eh]*m; c['eq']+=[eQ/QL.min()*UP]*m; c['eph']+=[eph]*m; c['eG']+=[(env+rk)/GL*UP]*m; c['eK']+=list(ek); c['jq']+=[1.01*jn/QL.min()]+[0.]*(m-1)
            if pi==0: c['T']=thl.n0()
        info.append((eh,eQ,eph,env,eK)); log('panel %d/%d residuals h %.1e Q %.1e ph %.1e nu %.1e K %.1e jump %.1e  %.1fs'%(pi+1,len(o),eh,eQ,eph,env,eK,jn,time.time()-t0),flush=True)
        st={k:f[k].end(1) for k in st if k!='Qe'}; st['Qe']=Q.end(1); last=dict(R=R,Q=Q,G=G,K=K,ph=ph)
    for c in C:
        for k in keys: c[k]=np.vstack(c[k]) if np.ndim(c[k][0]) else np.array(c[k])
    return C,last,info,sig,ds
def lastline(last,sig,ds,ws,n):
    """approximate values at l=L0 at centers of n equal cells of the half period, with radius (cell + s-interval + rounding)"""
    U=(np.arange(n)+.5)*HP/n; r={}
    for nm,g in last.items(): r[nm]=(g.ev(U,[1.],sig)[0],(g.nU()*HP/n/2+g.nS(ws)*ds+g.n0()*PADF+g.e0)*1.0001)
    return r
def tail(v,e,smax,M0,extra=1.08):
    """v from lastline, e from propagate. Checks the hypotheses of the tail lemma. All decisive operations in arb."""
    n=len(v['R'][0]); nc=len(e['q']); d=HP/n; ci=lambda i:[min(nc-1,int(np.floor(i*d/D-1e-9))) if i else 0,min(nc-1,int(np.floor((i+1)*d/D+1e-9)))]
    def ball(nm,i,err=0.): return arb(float(v[nm][0][i]),float((v[nm][1]+err)*1.000001))
    E={k:np.array([max(e[k][a] for a in ci(i)) for i in range(n)]) for k in ('q','K','ph','Ga','S3')}; sM=arb(smax)*arb(M0); be,a0,S,f0=[],[],[],[]
    for i in range(n):
        R=ball('R',i,E['S3'][i]); Q=ball('Q',i)*arb(0,float(E['q'][i])).exp(); G=ball('G',i)*arb(0,float(E['Ga'][i])).exp(); K=ball('K',i,E['K'][i]); nu=G-R*K; ph=ball('ph',i,E['ph'][i])
        be.append(nu/R); a0.append(R*K/nu); S.append(Q/R); f0.append(abs(ph))
        if not (R>0 and nu>0 and Q>0): return dict(ok=False,why='sign')
    hi=lambda x:float(x.mid())+float(x.rad())
    bf,af,sf,ff=[np.array([float(x.mid()) for x in y]) for y in (be,a0,S,f0)]; au,su,fu=[np.array([hi(x) for x in y]) for y in (a0,S,f0)]; bl=np.array([float(x.mid())-float(x.rad()) for x in be]); s0=float(sM.mid())
    Ih=lambda q:(lambda T:(1+au)*np.expm1(T*q)/T-q)((s0+fu+q*s0)**2)
    q=np.full(n,2*(su/bl).mean()/(1-af.mean()))                    # float construction of the barrier: periodic solution of q'=be(1-exp(I-q))-extra*S
    for it in range(400):
        with np.errstate(all='ignore'):
            r=-np.expm1(Ih(q)-q); c=np.where(r>0,bl,2*bf-bl)*r/q; I=np.r_[0,np.cumsum(c*d)]; ex=np.exp(-I)
            if not np.isfinite(I).all() or I[-1]<=0: return dict(ok=False,why='no barrier (float search)')
            J=np.r_[0,np.cumsum(extra*su*(ex[:-1]+ex[1:])/2*d)]; node=(J[-1]/(1-ex[-1])-J)/ex; qn=(node[1:]+node[:-1])/2
        if not np.isfinite(qn).all() or qn.max()>1: return dict(ok=False,why='no barrier (float search)')
        if abs(qn-q).max()<1e-13: break
        q=qn
    node=node[:-1]; N=[arb(float(x)) for x in node]; N.append(N[0]); step=A_HP/n; marg=np.inf; mean=arb(0); RB=arb(0); worstA=0.
    for i in range(n):
        qq=N[i].union(N[i+1]); 
        if not qq>0: return dict(ok=False,why='q<=0')
        T=(sM+f0[i]+qq*sM)**2; X=(1+a0[i])*(T*qq).exp(); In=(1+a0[i])*((T*qq).exp()-1)/T-qq; slope=(N[i+1]-N[i])/step; rhs=be[i]*(1-(In-qq).exp())-S[i]; m=rhs-slope
        if not m>0: return dict(ok=False,why='inequality fails at cell %d'%i,value=m.str(6))
        marg=min(marg,float(m.lower())/su[i]); mean+=(X-1)*be[i]*In.exp()*step; worstA=max(worstA,hi(X-1)); RB=max(RB,(ball('R',i,E['S3'][i])*qq.exp()).upper(),key=lambda x:float(x))
    mean/=A_HP; return dict(node=node.tolist(),ok=bool(mean<1),q=(node.min(),node.max()),margin=marg,meana=hi(mean)*(1+1e-12),amax=worstA,RC=float(RB)*(1+1e-12),a0mean=float((af*bf).mean()))
def box(sc,ws,L0,nsub=2,log=print,tag=None,ntail=1500):
    M0,Dp=supphic(); t=time.time(); ck=OUT+'/stageA_%.7f_%.7f_%g_%d_%d.pkl'%(sc,ws,L0,nsub,Nh)
    if os.path.exists(ck): r=pickle.load(open(ck,'rb'))
    else:
        r=stageA(sc,ws,L0,nsub,log)
        if r is not None: pickle.dump(r,open(ck+'.tmp','wb')); os.replace(ck+'.tmp',ck)
    if r is None: return dict(s=(sc-ws,sc+ws),ok=False,why='sign of approximate solution')
    C,last,info,sig,ds=r; res=dict(code=hashlib.sha256(b''.join(open(HERE+'/'+f,'rb').read() for f in ('cert.py','errprop.py','solve.py'))).hexdigest()[:16],par=(Nh,Ln,Sn,NU,B,D),s=(sc-ws,sc+ws),L0=L0,M0=M0,Dphi=Dp,maxres=[float(x) for x in np.max(info,axis=0)],sub=[]); tA=time.time()-t
    for c,sg in zip(C,sig):
        smax=sc+ws*sg+ds; e=propagate(c,D,Dp*smax,1e-20,0.,cap=.1,hist=True)
        if e is None: res['sub'].append(dict(ok=False,why='error bound did not close')); continue
        v=lastline(last,sg,ds,ws,ntail); 
        T=[(tail(v,e,smax,M0,ex),ex) for ex in (1.3,1.2,1.15,1.12,1.09,1.06)]; w,ex=min(T,key=lambda t:t[0].get('meana',9.) if t[0]['ok'] else 9.)   # free choice of the barrier; tail() decides
        w.pop('node',0); w.update(extra=ex,s=(sc+ws*sg-ds,smax),errors={k:float(np.max(e[k])) for k in ('h','q','ph','K','Ga','S3')}); res['sub'].append(w)
    res.update(ok=all(w['ok'] for w in res['sub']),timeA=tA,time=time.time()-t); return res
if __name__=='__main__':
    sc,ws,L0,nsub=float(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]); os.makedirs(OUT,exist_ok=True); fn=OUT+'/box_%.7f_%.7f.json'%(sc-ws,sc+ws)
    if os.path.exists(fn) and json.load(open(fn))['ok']: print('done before',fn); sys.exit()
    r=box(sc,ws,L0,nsub); json.dump(r,open(fn+'.tmp','w'),indent=1,default=float); os.replace(fn+'.tmp',fn); print(json.dumps(r,default=float))
