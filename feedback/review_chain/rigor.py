"""PATHCERT box with every float evaluation replaced by ball arithmetic (python-flint, 128 bits).
1 Pl.ev: exact integer coefficients -> arb matrix products; the float value of the author is compared (largest difference / coefficient norm).
2 Lemma 1 recursion: written again from PATHCERT 3.1 in arb with outward rounding (prop). The author's float recursion is run on the same input.
3 tail(): the author's arb code with my error bounds, and my own barrier with my own check of (3.1),(3.2).
4 asym: size of the part of the polynomials that is not real (floor division in integrate()).
args: center halfwidth l0 nsub   (env NH)"""
import sys,os,json,time
H0=os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode=True; sys.path.insert(0,H0+'/../pathcert')
import numpy as np, cert
from cert import *
from flint import arb,arb_mat,fmpz
PREC=128; STAT=dict(ev=0.,rad=0.,asym=0.,nev=0)
def lo(x): return float(np.nextafter(float(x.lower()),-np.inf))
def hi(x): return float(np.nextafter(float(x.upper()),np.inf))
_np_ev=Pl.ev; _tab={}
def cheb_arb(n,x):
    a=[arb(1),arb(float(x))]
    for m in range(2,n+1): a.append(2*arb(float(x))*a[-1]-a[-2])
    return a
def ev(s,U,x,sg):
    p0=ctx.prec; ctx.prec=PREC
    nk,nm,nj=s.re.shape; L,S=nm//2,nj//2
    if not hasattr(s,'_c'):
        s._c={}; STAT['asym']=max(STAT['asym'],float((abs(s.re-s.re[::-1]).sum()+abs(s.im+s.im[::-1]).sum())/ONE)) if s.k0==-s.ks()[-1] else 9.
        s._m=[arb_mat(nk*nm,nj,[arb(fmpz(int(v))) for v in q.ravel()]) for q in (s.re,s.im)]
    if sg not in s._c:
        t=cheb_arb(S,sg); v=arb_mat(nj,1,[t[abs(j-S)]/ONE for j in range(nj)]); s._c[sg]=[arb_mat(nk,nm,(m*v).entries()) for m in s._m]
    key=(s.k0,nk,len(U),float(U[0]))
    if key not in _tab:
        o=arb(OMn)/OMd; A=[[arb(int(k))*o*arb(float(u)) for u in U] for k in s.ks()]; _tab[key]=(arb_mat([[a.cos() for a in r] for r in A]),arb_mat([[a.sin() for a in r] for r in A]))
    C,Sn_=_tab[key]; kx=(nm,tuple(map(float,x)))
    if kx not in _tab: T=[cheb_arb(L,y) for y in x]; _tab[kx]=arb_mat([[t[abs(m-L)] for t in T] for m in range(nm)])
    re,im=s._c[sg]; X=_tab[kx].transpose()
    V=(X*re.transpose())*C-(X*im.transpose())*Sn_; e=V.entries(); r=np.array([float(v.mid()) for v in e]).reshape(len(x),len(U)); n0=s.n0(); STAT['rad']=max(STAT['rad'],max(float(v.rad()) for v in e)/n0)
    STAT['ev']=max(STAT['ev'],float(abs(r-_np_ev(s,U,x,sg)).max()/n0)); STAT['nev']+=1; ctx.prec=p0; return r
# ---- Lemma 1 in arb
A=lambda f:np.array([arb(float(v)) for v in np.ravel(f)],dtype=object)
Ex=np.frompyfunc(lambda v:v.exp(),1,1); Em=np.frompyfunc(lambda v:v.expm1(),1,1); Up=lambda a:np.array([hi(v) for v in a])
def sh(e): return np.r_[e[1:],max(e[0],e[1])]               # floats
def prop(c,Dph,e0h,cap=.1):
    """state: float upper bounds; every step computed in arb and rounded up"""
    J,nc=c['th'].shape; d=arb(1)/64; z=np.zeros(nc); Eh,Eq,qm,hm=z+e0h,z.copy(),z.copy(),z+e0h; S1=S2=S3=S4=Ga=A(z); Sp=arb(0); habs=z; Qi=np.inf; Dp=arb(float(Dph)); H=[]; nit=0
    for j in range(J):
        th,K,G,Q,QL,RL,ph=[A(c[k][j]) for k in ('th','K','G','Q','QL','RL','ph')]; habs=np.maximum(habs,c['h'][j]); ha=A(habs); Qi=min(Qi,c['QL'][j].min()); eps={k:arb(float(c[k][j])) for k in ('eh','eq','eph','eG','eK')}; em=arb(float(max(c['eph'][:j+1])))
        Eq=Up(A(Eq)+arb(float(c['jq'][j]))); gh,gq=1.05*np.maximum(Eh,sh(Eh))+1e-13,1.05*np.maximum(Eq,sh(Eq))+1e-13; l=(j+1)*d
        for it in range(200):
            nit+=1; qb,hb=np.maximum(qm,gq),np.maximum(hm,gh)
            if max(qb.max(),hb.max())>cap: return None
            qb,hb,ah,aq=A(qb),A(hb),A(gh),A(gq); E2=Ex(2*qb); s1=Q*ah; s2=Q*A(c["h"][j])*Em(aq); s3=Q*Em(aq); ep=Up(E2*(hb+(ha+ph)*Em(qb)+em/arb(float(Qi))))
            if j:
                B=z
                for k in range(4): B=np.maximum(B,Up(E2*(S1+S2+ph*S3+Sp+(k+1)*d/4*(s1+s2+ph*s3+eps['eph']))/(RL+k*d/4*QL)))
                ep=np.minimum(ep,B)
            ep_=A(ep); et=ah+ep_
            if j:
                d2=et*(2*th+A(np.minimum(Up(et),Up(Dp*l+th)))); ga=Ga+d*(Q/RL*(E2*d2+th*th*Em(2*qb))+eps['eG']); w=ga+aq; s4=G*Q*(Ex(w)*d2+th*th*Em(w))+eps['eK']; B=z
                for k in range(4): B=np.maximum(B,Up((S4+(k+1)*d/4*s4)/(RL+k*d/4*QL)**2))
                eK=E2*A(B)+Em(2*qb)*K
            else:                                              # cell at the center: |th~|<=T l, |theta|<=D_s l, eps_K<=eK[0] l
                T=arb(float(c['T'])); ga=d*(Q/QL*(E2*et*(Dp+3*T)+T*T*d*Em(2*qb))+eps['eG']); w=ga+aq; x=G*Q*(Ex(w)*et*(Dp+3*T)+T*T*d*Em(w))+eps['eK']; eK=E2*x/2/QL**2+Em(2*qb)*K; s4=x*d
            sh_=Up((K+eK)*ep_+th*eK+eps['eh']); sq=Up(eK+eps['eq']); ms,mq=np.maximum(sh_,sh(sh_)),np.maximum(sq,sh(sq))
            nh,nq=Up(A(np.maximum(Eh,sh(Eh)))+d*A(ms)),Up(A(np.maximum(Eq,sh(Eq)))+d*A(mq))
            if (nh<=gh).all() and (nq<=gq).all(): break
            gh,gq=np.maximum(gh,1.02*nh),np.maximum(gq,1.02*nq)
        else: return None
        S1,S2,S3,S4,Ga=[A(Up(v)) for v in (S1+d*s1,S2+d*s2,S3+d*s3,S4+d*s4,ga)]; Sp=arb(hi(Sp+d*eps['eph'])); kl=np.array([max(lo(v),0.) for v in A(c['KL'][j])-eK]); kl=np.minimum(kl,np.r_[kl[1:],min(kl[0],kl[1])])
        qm,hm=np.maximum(qm,nq),np.maximum(hm,nh); Eh,Eq=Up(A(sh(Eh))*Ex(-d*A(kl))+d*A(ms)),Up(A(sh(Eq))+d*A(mq))
    return dict(h=nh,q=qm,ph=ep,K=Up(eK),Ga=Up(ga),S3=Up(S3),nit=nit)
def mytail(v,e,smax,M0,fac):
    """own barrier: periodic solution of the LINEAR equation q'=b(1-a)q-fac*S (float), then (3.1),(3.2) in arb"""
    n=len(v['R'][0]); d=HP/n; nc=len(e['q']); f=lambda nm,i,x=0.:arb(float(v[nm][0][i]))+arb(0,float((v[nm][1]+x)*1.000001)); sM=arb(smax)*arb(M0); W=[]
    for i in range(n):
        ks=[k for k in range(nc) if k/64<=(i+1)*d+1e-9 and (k+1)/64>=i*d-1e-9]; E={k:max(e[k][a] for a in ks) for k in ('q','K','ph','Ga','S3')}
        R=f('R',i,E['S3']); Q=f('Q',i)*arb(0,E['q']).exp(); G=f('G',i)*arb(0,E['Ga']).exp(); K=f('K',i,E['K']); nu=G-R*K; W.append((nu/R,R*K/nu,Q/R,abs(f('ph',i,E['ph'])),R))
    b,a,S=[np.array([float(w[k].mid()) for w in W]) for k in range(3)]; Su=np.array([hi(w[2]) for w in W]); best=None
    X=np.r_[0,np.cumsum(b*(1-a)*d)]; q=np.ones(n)*0
    for _ in range(60):                                        # quadratic correction by iteration
        T=(sM.__float__()*(1+q)+np.array([hi(w[3]) for w in W]))**2; Jq=lambda q:(1+a)*np.expm1(T*q)/T-q; r=np.where(q>0,-np.expm1(Jq(q)-q)/np.where(q>0,q,1),1-a); X=np.r_[0,np.cumsum(b*r*d)]
        if X[-1]<=0: return None
        J=np.r_[0,np.cumsum(fac*Su*np.exp(-(X[:-1]+X[1:])/2)*d)]; nd=(J[-1]/(1-np.exp(-X[-1]))-J)*np.exp(X); q=(nd[1:]+nd[:-1])/2
        if not np.isfinite(q).all() or q.max()>1: return None
    nd[-1]=nd[0]; st=arb.pi()*OMd/OMn/n; m=arb(0); mg=9.
    for i,(be,a0,S_,ph,R) in enumerate(W):
        x,y=arb(float(nd[i])),arb(float(nd[i+1])); z=x.union(y); T=(sM*(1+z)+ph)**2; E_=(1+a0)*(T*z).exp(); J=((1+a0)*((T*z).exp()-1))/T-z; g=be*(1-(J-z).exp())-S_-(y-x)/st
        if not (g>0 and z>0): return None
        mg=min(mg,lo(g/S_)); m+=(E_-1)*be*J.exp()/n
    return dict(meana=hi(m),margin=mg,qmax=float(nd.max()),RC=max(hi(R*arb(float(nd.max())).exp()) for *_,R in W))
def supphi_arb(n=4000):                                        # sup of phi_c and phi_c' with arb, cells of [0,P]
    r=[]
    for dd in (0,1):
        m=0.; o=arb(OMn)/OMd
        for i in range(n):
            x=arb.pi()*2*(2*i+1)/(2*n)+arb(0,float(np.pi/n)*1.0001); y=arb.pi()*2*(2*i+1)/(2*n); f=lambda x,dd:sum(((k*o)**dd*((a*(k*x).cos()+b*(k*x).sin()) if dd%2==0 else (b*(k*x).cos()-a*(k*x).sin()))*(-1)**(dd//2) for k,(a,b) in AB.items()),arb(0))/10000
            m=max(m,hi(abs(f(y,dd)+f(x,dd+1)/o*arb(0,float(np.pi/n)*1.0001))))
        r.append(m)
    return r
if __name__=='__main__':
    sc,ws,L0,nsub=float(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]); fn=H0+'/out/rig_%.7f_%.7f.json'%(sc-ws,sc+ws)
    if os.path.exists(fn): print('done',fn); sys.exit()
    Pl.ev=ev; t0=time.time(); M0,Dp=supphic(); Ma=supphi_arb(); assert Ma[0]<M0*(1+1e-3) ; r=stageA(sc,ws,L0,nsub,lambda *a,**k:None); tA=time.time()-t0; assert r; C,last,info,sig,ds=r; res=dict(s=(sc-ws,sc+ws),M0=(M0,Ma[0]),Dphi=(Dp,Ma[1]),maxres=float(np.max(info)),sub=[])
    for c,sg in zip(C,sig):
        smax=sc+ws*sg+ds; f=propagate(c,D,Dp*smax,1e-20,0.,cap=.1); e=prop(c,Dp*smax*(1+1e-15),1e-20)
        if e is None or f is None: res['sub'].append(dict(ok=False,closed=(e is not None,f is not None))); print('not closed',flush=True); continue
        v=lastline(last,sg,ds,ws,1500); T=[tail(v,e,smax,M0,ex) for ex in (1.3,1.2,1.15,1.12,1.09,1.06)]; T=[w for w in T if w['ok']]; w=min(T,key=lambda w:w['meana']) if T else dict(ok=False); w.pop('node',0); my=[mytail(v,e,smax,M0,x) for x in (1.1,1.3)]
        k7=('h','q','ph','K','Ga','S3'); w.update(s=(sc+ws*sg-ds,smax),mine={k:float(np.max(e[k])) for k in k7},author={k:float(np.max(f[k])) for k in k7},ratio_minmax=[float(min(np.min(e[k]/f[k]) for k in k7)),float(max(np.max(e[k]/f[k]) for k in k7))],nit=e['nit'],mytail=my); res['sub'].append(w); print(w,flush=True)
    res.update(ok=all(w['ok'] for w in res['sub']),stat=STAT,timeA=tA,time=time.time()-t0); json.dump(res,open(fn,'w'),indent=1,default=float); print(json.dumps(res,default=float))
