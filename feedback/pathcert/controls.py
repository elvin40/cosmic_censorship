"""Controls and cross-checks. args: iv | bound | neg | march"""
import sys; import cert; from cert import *
def polys(sc,ws,i,npan):
    o=solve(sc+ws*cheb(cert.Sn)[0],np.arange(0,npan*PW+1e-9,PW),cert.Ln,cert.NU,cert.Nh); p=o[i]; f={k:topoly(p[k],k in('h','ph')) for k in ('h','ph','nu','K','Q')}; f['R']=integrate(f['Q']); L=f['R'].re.shape[1]//2
    R0=np.fft.fft(p['R'][:,0],axis=-1)/NU; C=TS@R0; ks=f['R'].ks(); st=np.zeros((len(ks),2*Sn+1),complex)                      # start values of R
    for j in range(Sn+1): st[:,Sn+j]=st[:,Sn-j]=C[j][ks%NU]*(1 if j==0 else .5)
    q=lambda x:np.array([[int(v) for v in r] for r in np.rint(x*2.**B)],dtype=object); f['R'].setstart((q(st.real),q(st.imag))); f['Q']=f['R'].dl(); return f
def resid(f):
    h,ph,nu,K,R,Q=[f[k] for k in ('h','ph','nu','K','R','Q')]; th=h-ph; KQ=K*Q; G=nu+(R*K).tr(); W=(th*th).tr(); q=(G*W).tr()
    return dict(h=h.dl()-h.dU()+K*th,Q=Q.dl()-Q.dU()+Q-KQ,ph=R*ph.dl()-Q*th,nu=nu.dl()-KQ,K=R*((KQ+KQ).tr()+(R*K.dl()).tr())-q*Q)
def iv():
    """second library: mpmath interval arithmetic, pointwise values and derivatives of the polynomials, formulas without truncation"""
    from mpmath import iv as I, mpf; import random; I.prec=110; random.seed(1); one=I.mpf(2)**-B
    f=polys(.96875,1/32,3,4); r=resid(f); worst=0
    for t in range(4):
        U,x,sg=[I.mpf(random.random()*a+b) for a,b in ((3.4,0),(2,-1),(2,-1))]
        def T(n,y):                                            # T_m, T_m' for m=0..n by recursion
            a,b=[I.mpf(1),I.mpf(y)],[I.mpf(0),I.mpf(1)]
            for m in range(2,n+1): a.append(2*y*a[-1]-a[-2]); b.append(2*a[m-1]+2*y*b[-1]-b[-2])
            return a,b
        def val(p,w):                                          # value, d_l, d_U
            L,S=p.re.shape[1]//2,p.re.shape[2]//2; a,b=T(L,x); c,_=T(S,sg); v=[I.mpf(0)]*3; w0=I.mpf(OMn)/OMd
            for i,k in enumerate(p.ks()):
                sr=[sum(p.re[i,m,j]*c[abs(j-S)] for j in range(2*S+1)) for m in range(L,2*L+1)]; si=[sum(p.im[i,m,j]*c[abs(j-S)] for j in range(2*S+1)) for m in range(L,2*L+1)]
                g=lambda s,z:sum((1 if m==0 else 2)*s[m]*z[m] for m in range(L+1))*one
                ar,ai,dr,di=g(sr,a),g(si,a),g(sr,b)*8,g(si,b)*8; C,Sg=I.cos(int(k)*w0*U),I.sin(int(k)*w0*U)
                v[0]+=ar*C-ai*Sg; v[1]+=dr*C-di*Sg; v[2]+=-(ar*Sg+ai*C)*int(k)*w0
            return v
        V={k:val(p,0) for k,p in f.items()}; h,ph,nu,K,R,Q=[V[k] for k in ('h','ph','nu','K','R','Q')]; th=h[0]-ph[0]
        e=dict(h=h[1]-h[2]+K[0]*th,Q=Q[1]-Q[2]+Q[0]-K[0]*Q[0],ph=R[0]*ph[1]-Q[0]*th,nu=nu[1]-K[0]*Q[0],K=2*R[0]*Q[0]*K[0]+R[0]**2*K[1]-(nu[0]+R[0]*K[0])*th**2*Q[0])
        for k in e:
            w=val(r[k],0)[0]; d=float(abs(e[k]-w).b); ok=d<=r[k].e0*1.001+1e-22; worst=max(worst,d); print('point',t,k,'mpmath value %.3e  polynomial value %.3e  difference %.1e <= tracked error %.1e: %s; bound %.1e holds: %s'%(float(e[k].mid),float(w.mid),d,r[k].e0,ok,r[k].sup(),bool(abs(e[k]).b<=r[k].sup())),flush=True); assert ok
        print('   R_l-R_U-(nu-R) = %.1e (identity not used by the solver)'%float((R[1]-R[2]-nu[0]+R[0]).mid),' K range check Q-R_l %.1e'%float((Q[0]-R[1]).mid))
def bound():
    """soundness of the error lemma: exact difference of two solutions (s and s+d) against propagate with initial error d*M"""
    from pilot1 import cells
    M0,Dp=supphic()
    for s,d in ((.45,1e-8),(.7,1e-9),(.7,1e-6),(.85,1e-10),(1.,1e-11),(1.,-1e-11)):
        C,o=cells(np.array([s]),L=8.,n=16,Nu=128,eps=1e-14); C['jq']=0*C['eh']; o2=solve([s+d],np.arange(0,8.01,.25),16,128); e=propagate(C,D,Dp*(s+abs(d)),abs(d)*M0*1.001,1e-14,cap=.1,hist=True)
        if e is None: print(s,d,'not closed'); continue
        for l in (1,2,4,8):
            p,q=o[round(l/.25)-1],o2[round(l/.25)-1]; H=e['hist'][round(l/D)-1]; g=lambda r:np.log(r['nu']+r['R']*r['K'])
            act=[abs(p['h']-q['h']).max(),abs(np.log(p['Q']/q['Q'])).max(),abs(p['ph']-q['ph']).max(),abs(p['K']-q['K']).max(),abs(g(p)-g(q)).max()]; print('s %.1f d %.0e l=%d actual/bound (h,logQ,phi,K,logG):'%(s,d,l),*['%.1e/%.1e'%(a,b) for a,b in zip(act,H[1:])],'all below:',all(a<=b for a,b in zip(act,H[1:])),flush=True)
def neg():
    cert.Sn=2; cert.TS=cheb(2)[2]; q=lambda *a,**k:None
    def run_(nm,pert=None,L0=8.,mut=None,sc=.7109375):
        r=stageA(sc,2.**-20,L0,1,q,pert)
        if r is None: return print(nm,'-> stops: sign not certified',flush=True)
        C,last,info,sig,ds=r; M0,Dp=supphic(); 
        if mut: mut(C[0],last)
        e=propagate(C[0],D,Dp*sc*1.0001,1e-20,0.,cap=.1)
        if e is None: return print(nm,'max residual %.1e -> error bound does not close'%np.max(info),flush=True)
        v=lastline(last,sig[0],ds,2.**-20,1000)
        w=tail(v,e,sc+1e-5,M0*(2 if nm[0]=='6' else 1),extra=.9 if nm[0]=='7' else 1.08); print(nm,'max residual %.1e ->'%np.max(info),{k:w[k] for k in w if k in('ok','why','value','margin','meana','RC')},flush=True)
    only=sys.argv[2] if len(sys.argv)>2 else '01234567'; run=lambda nm,*a,**k:run_(nm,*a,**k) if nm[0] in only else None
    run('0 reference')
    def p1(o): o[9]['h']=o[9]['h']+1e-3*np.sin(3*OM*np.arange(NU)*P/NU)*(o[9]['l']-o[9]['a'])[None,:,None]   # a change constant in l is removed by setstart, so it must depend on l
    def p2(o): o[5]['K']=o[5]['K']*1.001
    def p3(o):
        for p in o: p['h']=p['h']*1.001; p['ph']=p['ph']*1.001
    run('1 h changed by 1e-3 in one panel',p1); run('2 K changed by 0.1 % in one panel',p2); run('3 h and phi multiplied by 1.001 (solution of another central field)',p3)
    run('4 tail started at l0=5',L0=5.)
    def m5(c,last): last['K'].re=last['K'].re*2; last['K'].im=last['K'].im*2
    run('5 K at l0 multiplied by 2',mut=m5); run('6 bound of the field multiplied by 2 (weaker but true hypothesis)'); run('7 barrier built with 0.9 of the source: the ball arithmetic check itself must refuse it')
def tail2():
    """the tail inequality of two sub-intervals again, in mpmath interval arithmetic, from the stored line values and the barrier nodes"""
    from mpmath import iv as I; I.prec=80; import pickle
    for sc,ws,L0,N in ((.71875,.03125,7.5,49),(.984375,.015625,8.5,57)):
        C,last,info,sig,ds=pickle.load(open(OUT+'/stageA_%.7f_%.7f_%g_%d_%d.pkl'%(sc,ws,L0,4,N),'rb')); M0,Dp=supphic(); sg=sig[-1]; smax=sc+ws*sg+ds; n=1500
        e=propagate(C[-1],D,Dp*smax,1e-20,0.,cap=.1); v=lastline(last,sg,ds,ws,n); w=tail(v,e,smax,M0,1.12); assert w['ok']; q=w['node']+w['node'][:1]
        HPi=I.pi*OMd/OMn; d=HP/n; worst=9.; mean=I.mpf(0); nc=len(e['q']); pm=lambda c,r:I.mpf(float(c))+I.mpf([-float(r),float(r)])
        for i in range(n):
            ci=[k for k in range(nc) if k*D<=(i+1)*d+1e-9 and (k+1)*D>=i*d-1e-9]; E={k:max(e[k][a] for a in ci) for k in ('q','K','ph','Ga','S3')}; b=lambda nm,x=0.:pm(v[nm][0][i],(v[nm][1]+x)*1.000001)
            R=b('R',E['S3']); Q=b('Q')*I.exp(pm(0,E['q'])); G=b('G')*I.exp(pm(0,E['Ga'])); K=b('K',E['K']); nu=G-R*K; f=abs(b('ph',E['ph'])); be=nu/R; a0=R*K/nu
            z=I.mpf([min(q[i],q[i+1]),max(q[i],q[i+1])]); T=(I.mpf(smax)*I.mpf(M0)*(1+z)+f)**2; J=(1+a0)*(I.exp(T*z)-1)/T-z; m=be*(1-I.exp(J-z))-Q/R-(I.mpf(q[i+1])-I.mpf(q[i]))*n/HPi; assert m.a>0; worst=min(worst,float((m/(Q/R)).a)); mean+=((1+a0)*I.exp(T*z)-1)*be*I.exp(J)/n
        print('s up to %.6f: inequality holds in mpmath on all %d cells, smallest margin/S %.4f (arb: %.4f), <a> <= %.5f (arb: %.5f)'%(smax,n,worst,w['margin'],float(mean.b),w['meana']))
def march():
    """third code: second order march of echoing/per.py (written earlier by another author) against the polynomials"""
    sys.path.insert(0,HERE+'/../echoing'); import per
    for s in (.45,.7,1.):
        r=[]
        o=solve(s,np.arange(0,8.01,.25),16,128)
        for n in (480,960,1920):
            S=per.march(s*phic(np.arange(n)*P/n),P,L=8.); i=np.arange(0,n,n//32); m=int(6/S['D']); l=m*S['D']; p=o[23] if l<=6 else o[24]; x=(l-p['a'])/.125-1; W=np.cos(np.arange(17)*np.arccos(x))@cheb(16)[2]; g=lambda f:np.fft.irfft(np.fft.rfft(W@p[f][0]),2048)[::64]*16
            a=S['g']/S['gb']-1; r.append((abs(S['R'][m,i]-g('R')).max(),abs(S['h'][m,i]-g('h')).max(),abs(a[m,i]-g('R')*g('K')/g('nu')).max()))
        print('s',s,'l=6, max difference in (R,h,a) for 480, 960, 1920 nodes:',*['%.1e %.1e %.1e |'%t for t in r],flush=True)
if __name__=='__main__': dict(iv=iv,bound=bound,neg=neg,march=march,tail2=tail2)[sys.argv[1]]()
