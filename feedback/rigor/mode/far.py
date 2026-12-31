"""Rigorous upper bounds of the column norms |T e|/|e|, T=O^-1 A, for ALL unit vectors e=(field j, m0, n0): blocks of (m0,n0) in ball arithmetic (centers in double, radii with explicit rounding terms), bisected until the bound is <= theta or the block is one point.
Points with bound > theta go to the list for cols.py. The region m0>=MI or n0>=NI is covered by the hand bound (function outer).
args: ref.npz k1 k2 g0,g1,g2,g3 Mr Nr theta out.json [field 0..3]"""
import sys,time
from common import *
class Far:
    def __init__(s,ref,Mr,Nr):
        s.r=ref; N=s.N=ref['norm']; s.Mr,s.Nr,s.mu=Mr,Nr,ref['mu']; k1,k2=N.k1,N.k2; s.Nn=Nr+50
        R,Rp=multipliers(ref['w']); A,Ap=multipliers(ref['w'],True); p=np.arange(-Mr+1,Mr)[:,None]; q=np.arange(-Nr+1,Nr)[None]; s.p,s.q=p[:,0],q[0]
        s.R,s.Rp,s.A,s.Ap=[full(X.astype(complex) if X.dtype!=complex else X) for X in (R,Rp,A,Ap)]; s.A,s.Ap=s.A.real,s.Ap.real
        s.tail=N.K2(s.mu)*ref['tail']*1.0001
        s.J=Nr+48                                       # depth of the recursion below n0
    def outer(s,MI,NI):
        """hand bound for m0>=MI or n0>=NI (Section 7 of the report)"""
        N,mu=s.N,s.mu; q=1/N.k2; c=2*(1+q)/(1-q); A=N.mult(s.r['wfull']); G=mu*N.gam()
        m3=lambda M,Nn:c*max(2/M,1/(mu*(Nn-1)+SH))           # |O^-1 restricted to m>=M or n>=Nn|
        MM,NN=s.r['wfull'].shape[1:]; near=max(m3(MI-MM,1e300) if MI>MM else 9e9, m3(1e300,NI-NN))
        return A*near+G*max(m3(MI,1e300),m3(1e300,NI/2)+q**(NI/2-2)*N.K2(mu))
    def cols(s,j,sg,mrel,nrel,m1,m2,n1,n2,ph=1.):
        """arrays of blocks [m1,m2]x[n1,n2]; sg=(-1)^n0. mrel: m0>=Mr (relative index p); else m0 single <Mr. Same for n. Returns upper bounds"""
        N,mu,Mr,Nr=s.N,s.mu,s.Mr,s.Nr; B=len(m1); k1,k2=N.k1,N.k2; mc,dm=(m1+m2)/2,(m2-m1)/2; nc,dn=(n1+n2)/2,(n2-n1)/2
        ni=np.arange(-s.J,Nr) if nrel else np.arange(0,s.Nn+Nr); Q=len(ni); Kp=2*Mr
        mi=np.zeros((4,Kp),int)
        for i in range(4): mi[i]=(np.arange(-Mr,Mr) if mrel else np.arange(0,2*Mr)); 
        par=(SM[:,None]+(SM[j] if mrel else 0)+mi)%2==0          # allowed m parity
        # w (B,4,Kp,Q): coefficients of A e ; wa: bound of sums of absolute values for rounding
        w=np.zeros((B,4,Kp,Q),complex); wa=np.zeros((B,4,Kp,Q))
        def take(X,mm,nn): ok=(abs(mm)<Mr)&(abs(nn)<Nr); return np.where(ok,X[np.clip(mm+Mr-1,0,2*Mr-2),np.clip(nn+Nr-1,0,2*Nr-2)],0)
        for i in range(4):
            Z,Za=s.R[i,j]+sg*s.Rp[i,j],s.A[i,j]+s.Ap[i,j]
            if not Za.any(): continue
            for b in range(1 if (mrel and nrel) else B):
                for ms in ((1,) if mrel or m1[b]==0 else (1,-1)):
                    for ns in ((1,) if nrel or n1[b]==0 else (1,-1)):
                        mm=(mi[i] if mrel else mi[i]-ms*int(m1[b]))[:,None]; nn=(ni if nrel else ni-ns*int(n1[b]))[None]; t=take(Z,mm,nn)*(ph if ms==1 else np.conj(ph)); ta=take(Za,mm,nn)
                        if mrel and nrel: w[:,i]+=t; wa[:,i]+=ta
                        else: w[b,i]+=t; wa[b,i]+=ta
        # mu S Gamma_1 e : divxi e_{n0} = 2 sum_k (-1)^k e_{n0-1-2k}
        co={0:((1,1),),1:()}[j] if SHARP else {0:((1,1),(2,-1)),1:((1,1-sg),),2:(),3:((3,1-sg),)}[j]
        for i,c in co:
            if c==0: continue
            for b in range(B):
                d=(-1-ni) if nrel else int(n1[b])-1-ni; v=np.where((d>=0)&(d%2==0),2.*c*mu*np.where(d//2%2==0,1,-1),0.); row=np.flatnonzero(mi[i]==(0 if mrel else int(m1[b]))); w[b,i,row]+=v*ph; wa[b,i,row]+=abs(v)
        nodd=((ni+(0 if not nrel else (0 if sg==1 else 1)))%2==1); w[:,0]*=nodd; wa[:,0]*=nodd   # projection on odd n
        w*=par[None,:,:,None]; wa*=par[None,:,:,None]
        m=(mi[None]+(mc[:,None,None] if mrel else 0)).astype(float); off=0 if mrel else 1
        dl=(dm[:,None,None] if mrel else 0)/2+mu*(dn[:,None,None] if nrel else 0)
        # weights relative to e
        W1=k1**(mi[None].astype(float)-(0. if mrel else m1[:,None,None])); 
        if not mrel: W1=W1*np.where(mi[None]==0,1,2)/np.where(m1==0,1,2)[:,None,None]
        qn=ni[None].astype(float)-(0. if nrel else n1[:,None]); Wn=k2**qn
        if not nrel: Wn=Wn*np.where(ni[None]==0,1,2)/np.where(n1==0,1,2)[:,None]
        rq=1/k2; tc=np.zeros((B,4,Kp,Q+2),complex); tr=np.zeros((B,4,Kp,Q+2)); tot=np.zeros(B); e=24*u; g=N.g/N.g[j]
        # recursion in unscaled t; radii unscaled as well
        st=np.array([2,1,1,1])
        for x in range(Q-1,-1,-1):
            n=(nc[:,None,None] if nrel else 0)+ni[x]; L=.5j*m+mu*(n+1)+SH; aL=abs(L)*(1-4*u)
            lo=aL-dl; iL=np.conj(L)/(aL*aL); rL=np.where(dl>0,dl/(aL*np.maximum(lo,1e-300)),0.)
            for sl,sp in ((slice(0,1),2),(slice(1,4),1)):
                Ls,al,l_,il,rl=L[:,sl] if L.shape[1]>1 else L,aL[:,sl],lo[:,sl],iL[:,sl],rL[:,sl]
                Nu=-.5j*m[:,sl]+mu*(n+(1 if sp==2 else 0))-SH; f=Nu*il; rf=np.where(dl>0,2*dl/np.maximum(l_,1e-300),0.); rf=np.minimum(rf,2.)
                w0=w[:,sl,:,x]; w1=w[:,sl,:,x+sp] if x+sp<Q else 0*w0; a0=wa[:,sl,:,x]; a1=wa[:,sl,:,x+sp] if x+sp<Q else 0*a0; dw=w0-w1; t1=tc[:,sl,:,x+sp]; r1=tr[:,sl,:,x+sp]
                tc[:,sl,:,x]=dw*il-f*t1; tr[:,sl,:,x]=(abs(dw)*rl+r1+rf*abs(t1))*(1+e)+e*((a0+a1)*(1/al+rl)+abs(t1))
            v=tc[:,:,:,x]; tot+=(g[None,:,None]*W1*(abs(v.real)+abs(v.imag)+1.4143*tr[:,:,:,x])).sum((1,2))*Wn[:,x]
        if nrel:                                         # below the recursion: |t_n|<=|t_{n+1}| + sources of Gamma_1
            y=(abs(tc[:,:,:,:2])+tr[:,:,:,:2]).sum(3); tot+=1.4143*(g[None,:,None]*W1*y).sum((1,2))*Wn[:,0]/(1-rq)
            if co: tot+=N.K2(mu)*sum(abs(c)*g[i] for i,c in co)*2*mu*k2**(-s.J)/(1-rq*rq)
        return tot*(1+1e-11)+s.tail
def run(F,theta,MI,NI,js,save,log=True,chunk=48):
    todo=[]; Mr,Nn=F.Mr,F.Nn; geo=lambda a,b,r:[(int(x),int(y)-1) for x,y in zip(*(lambda v:(v[:-1],v[1:]))(sorted({a,b,*[int(a*r**k) for k in range(1,400) if a*r**k<b]})))]
    Ms,Ns=geo(Mr,MI,1.25),geo(Nn,NI,1.25); bad=[]; worst=0; cnt=0
    for j in js:
        for mrel in (0,1):
            for nrel in (0,1):
                key='%d%d%d'%(j,mrel,nrel)
                if key in save.d: bad+=save.d[key][0]; worst=max(worst,save.d[key][1]); cnt+=save.d[key][2]; continue
                b0,c0,w0=len(bad),cnt,worst; worst=0
                ml=Ms if mrel else [(m,m) for m in range(Mr) if (m-SM[j])%2==0]; nl=Ns if nrel else [(n,n) for n in range(Nn)]
                for sg in (1,-1):
                    if j==0 and sg==1: continue
                    st=[(a,b,c,d) for a,b in ml for c,d in nl if nrel or (1-2*(c%2))==sg]
                    while st:
                        z=st[-chunk:]; del st[-chunk:]; A=np.array(z,float); q=[F.cols(j,sg,mrel,nrel,*A.T,ph=ph) for ph in ((1.,) if mrel or 0 else (1.,1j))]; cnt+=len(z)
                        if len(q)==2: q=np.where(A[:,0]==0,q[0],np.maximum(q[0],q[1]))
                        else: q=q[0]
                        for (a,b,c,d),v in zip(z,q):
                            if v<=theta: worst=max(worst,v); continue
                            wm,wn=(b-a)/(a+1),(d-c)/(c+1)          # relative widths; smallest admissible steps 2
                            if (b-a)//2<1 and (d-c)//2<1:
                                for m in range(a,b+1):
                                    for n in range(c,d+1):
                                        if (m-SM[j])%2==0 and 1-2*(n%2)==sg: 
                                            if a==b and c==d: bad.append((j,m,n,float(v)))
                                            else: st.append((m,m,n,n))
                            elif wm>=wn and b>a: h=(a+b)//2; st+=[(a,h,c,d),(h+1,b,c,d)]
                            else: h=(c+d)//2; st+=[(a,b,c,h),(a,b,h+1,d)]
                    if log: print('field %d mrel %d nrel %d sg %2d: evaluated %d, list %d'%(j+1,mrel,nrel,sg,cnt,len(bad)),flush=True)
                save.put(key,[bad[b0:],worst,cnt-c0]); worst=max(worst,w0)
    return bad,worst,cnt
class Save:                                              # finished sections; a restarted run skips them
    def __init__(s,f): s.f=f; s.d=json.load(open(f)) if os.path.exists(f) else {}
    def put(s,k,v): s.d[k]=v; json.dump(s.d,open(s.f+'.tmp','w')); os.replace(s.f+'.tmp',s.f)
if __name__=='__main__':
    ref,k1,k2,g,Mr,Nr,th,out=sys.argv[1:9]; N=Norm(float(eval(k1)),float(eval(k2)),[float(x) for x in g.split(',')]); Mr,Nr,th=int(Mr),int(Nr),float(th); r=load(ref,Mr,Nr,N); F=Far(r,Mr,Nr); t=time.time(); print('tail contribution',F.tail,'|2 S Xi G2(w,.)| <=',N.mult(r['wfull']),'gamma1',N.gam(),'K2',N.K2(r['mu']),'C',N.quad())
    MI=1000
    while F.outer(MI,1e300)>th*.98: MI=int(MI*1.3)
    NI=1000
    while F.outer(1e300,NI)>th*.98: NI=int(NI*1.3)
    while F.outer(MI,NI)>th: MI,NI=int(MI*1.1),int(NI*1.1)
    print('hand bound for m0>=%d or n0>=%d : %.4f'%(MI,NI,F.outer(MI,NI)),flush=True); js=[int(sys.argv[9])] if len(sys.argv)>9 else range(2 if SHARP else 4); out=out.replace('.json','_%d.json'%js[0]) if len(sys.argv)>9 else out; bad,worst,cnt=run(F,th,MI,NI,js,Save(out+'.part')); json.dump(dict(ref=ref,k1=N.k1,k2=N.k2,g=list(N.g),Mr=Mr,Nr=Nr,theta=th,MI=MI,NI=NI,outer=F.outer(MI,NI),worst=worst,blocks=cnt,list=bad),open(out,'w')); print('DONE theta',th,'blocks',cnt,'list',len(bad),'max m',max(b[1] for b in bad),'max n',max(b[2] for b in bad),'time %.0f'%(time.time()-t))
