"""Two representatives modulo the shift. Phase 1, t0<=t<t_s: label rule k(x_g)=0 of CONE_THEOREM, started with l(psi)=0. At t_s (first time with x_f<=lam*x_i) psi^=psi'-l_t(psi')V; phase 2, t_s<=t<=t0+H: l_t(psi)=0, l_t = least squares of N on N[V] on (0,x_i(t)).
The cone at t0 and t0+H is defined by l(psi)=0, so it is a cone on the quotient. Kernels, conversion of the outer widths at t_s, margins, weight x^delta.  usage: LAB=6 two.py name:ref,.. lam w0s deltas [NRM]"""
from close import *
class H2:
    def __init__(h,o,lam):
        n=o.n; [setattr(h,k,getattr(o,k)) for k in 'n dt X K I lo xi rc new t H c xf'.split()]; h.lam=o.lam; F0=o.F; h1=Hat(o,'N'); b=h1.b; js=np.where((o.xf>0)&(o.xf<=lam*o.xi))[0]; js=js[js>0]; h.js=js=int(js[0]); d=np.zeros(n+1); d[0]=b[0]; P=np.array([1-F0['a'][j,-1]-o.lam+o.upto1(j,F0['mV'][j]) for j in range(n+1)])
        for j in range(n): d[j+1]=d[j]*(1+P[j]*o.dt/2)/(1-P[j+1]*o.dt/2)
        F=h.F=dict(h1.F); h.xg=np.where(np.arange(n+1)<js,o.xg,0.); D=d[:js+1,None]; h.pre={}   # pre: old representative at t_s
        for q,v in (('tau','tV'),('m','mV'),('kh','kV_')): z=F0[q][:js+1]-D*F0[v][:js+1]; F[q]=F[q].copy(); F[q][:js]=z[:js]; h.pre[q]=z[js]
        for j in range(js): a=np.arange(o.lo[j],o.K); x=o.X[j,a]; C=cum0((1+F0['a'][j,a])*F['m'][j,a],x); F['k'][j]=np.nan; F['k'][j,a]=np.interp(o.xg[j],np.r_[0,x],np.r_[0,C])-C
        h.rho,h.chi,h.eta=F['tau']/F['m'],F['kh']/F['m'],F['k']/F['m']; h.ok=all((F['m'][j,o.I[j]:]>0).all() for j in range(n+1)) and (h.pre['m'][o.I[js]:]>0).all(); h.pmin=min((F['m'][j,o.I[j]:]/F['m'][j,-1]).min() for j in range(n+1)); h.xgo=o.xg
class K2:
    """columns: core data at t0 (l=0,m_i=0), r(s), e(s) (phase 1, x_g>x_i)"""
    def __init__(q,h):
        n,dt,F,X,js=h.n,h.dt,h.F,h.X,h.js
        def ops(j,old):
            a=np.arange(h.lo[j],h.I[j]+1); x=X[j,a]; L=len(a); f=lambda y:F[y][j,a]; B,th,ka,A,Tt=f('B'),f('th'),f('ka'),f('a'),f('Tth'); C=cmat(0,x); M=(C*(2*th*B)[None,:])/(x*B)[:,None]; d=np.arange(L)
            Y=-((1+A)*ka)[:,None]*M; Y[d,d]+=1; W=C/x[None,:]; W[:,0]+=.5; Kh=(W*B[None,:])@Y/B[:,None]; Ck=(C/x[None,:]*(1+A)[None,:])@M; g=h.xgo[j]; ins=g<x[-1]
            ref=Ck[-1] if not ins else (Ck[0]*(g/x[0])**2 if g<=x[0] else (lambda i:Ck[i-1]+(Ck[i]-Ck[i-1])*(g-x[i-1])/(x[i]-x[i-1]))(np.searchsorted(x,g))); k=ref[None,:]-Ck
            R=(B/x)[:,None]*(-Kh+((1+A)*th)[:,None]*M-Tt[:,None]*k); R[d,d]+=(B/x)*A-h.lam; ts=(h.pre['tau'][a] if old and j==js else f('tau')).copy(); tv=f('tV').copy(); w=np.gradient(np.log(x)); Nm=2*np.diag(th)-A[:,None]*M; Nv=Nm@tv; lv=(Nv*w/x**2)@Nm; lv/=lv@tv
            if not old: ts-=tv*(lv@ts)
            return dict(a=a,x=x,R=R,ts=ts,tv=tv,lv=lv,nv=M[-1],sc=M[-1]@ts,Kh=Kh[-1],kl=k[-1],sv=-(B/x)*Tt*(not ins),ins=ins)
        def proj(p,Y,Z,sh):
            V=np.c_[p['ts'],p['tv']] if sh else p['ts'][:,None]; Q=np.vstack([p['nv'],p['lv']]) if sh else p['nv'][None]; Z=0*V if Z is None else Z[:,:V.shape[1]]; al=np.linalg.solve(Q@(V-Z),Q@Y); return Y-(V-Z)@al,al
        p=ops(0,False); N0=q.N0=len(p['a']); nc=N0+2*(n+1); P=np.zeros((h.K,nc)); a=p['a']; P[a,np.arange(N0)]=p['sc']; P[a],_=proj(p,P[a],None,True); q.Kc=np.zeros((n+1,nc)); q.Ke=np.zeros((n+1,nc)); q.Kt=np.zeros((n+1,nc)); q.Kc[0]=p['Kh']@P[a]/p['sc']; p=ops(0,js>0)
        for j in range(n):
            old=j+1<=js; p1=ops(j+1,old); a,a1=p['a'],p1['a']; O=P[a]; Y=O+dt/2*(p['R']@O); kold=p['kl']@O; ph1=j<js
            if ph1: Y[:,N0+n+1+j]+=dt/2*p['sv']*p['sc']
            rhs=np.zeros((len(a1),nc)); ia=np.searchsorted(a,a1[a1<=a[-1]]); nn=len(ia); rhs[:nn]=Y[ia]; S=np.eye(len(a1))-dt/2*p1['R']
            if ph1: rhs[:nn,N0+n+2+j]+=dt/2*p1['sv'][:nn]*p1['sc']
            if nn<len(a1): S[-1]=0; S[-1,-1]=1; rhs[-1]=0; rhs[-1,N0+j+1]=p1['sc']; U=np.zeros((len(a1),2)); U[-1]=p1['ts'][-1],p1['tv'][-1]; Z=np.linalg.solve(S,np.c_[rhs,U]); N_,al=proj(p1,Z[:,:-2],Z[:,-2:],not old)
            else: N_,al=proj(p1,np.linalg.solve(S,rhs),None,not old)
            if j+1==js: q.pre=p1['Kh']@N_/p1['sc']; p1=ops(js,False); N_,al=proj(p1,N_,None,True); q.al=al
            P[:]=0; P[a1]=N_; p=p1; q.Kc[j+1]=p['Kh']@N_/p['sc']; q.Kt[j+1]=abs(N_).max(0)/p['sc']
            q.Ke[j+1]=(p['kl']@N_+kold+2*al[-1]/dt)/2/p['sc'] if j+1>js else p['kl']@N_/p['sc']*p['ins']
        q.Ke[js]=q.Ke[js+1]; q.Kt[js+1:]; q.end=(p['x']/p['x'][-1],P[p['a']]/p['sc'])
def wid2(h,q,w0,om,beta=.5,fac=1.,it=3):
    n,dt,F,X,js=h.n,h.dt,h.F,h.X,h.js; N0=q.N0; oi=om(h.xi[0]); bw=np.r_[np.full(N0,beta*oi),np.ones(2*(n+1))][None,:]; Ka,Kb=abs(q.Kc)*bw,abs(q.Ke)*bw; ins=np.where(np.arange(n+1)<js,h.xg<h.xi*(1-1e-12),True); wi,wr,we_,G=(np.zeros(n+1) for _ in range(4)); a=np.arange(h.I[0],h.K); w=w0*om(X[0,a]); loss=0; nu=F['B'][0,h.lo[0]]/F['B'][0,h.I[0]]*beta*w0*oi; mx=[]
    dx=np.gradient(h.xi,dt); sp=np.array([max(0,dx[j]-h.xi[j]+F['B'][j,h.I[j]])/h.xi[j] if h.new[j] else 0. for j in range(n+1)])
    def rhs(j,a,w,ci,ei):
        x=X[j,a]; l=np.log(x); f=lambda y:F[y][j,a]; th,ka,A,B,P2=f('th'),f('ka'),f('a'),f('B'),f('P2'); r,c,e=h.rho[j,a],h.chi[j,a],h.eta[j,a]
        E=cumt(1-2*th*r+2*abs(th)*w,l); wc=np.exp(E)*(ci+cumt(abs(1-2*th*c)*w*np.exp(-E),l)); S=2*abs(th*e)*w; lg=np.log(max(h.xg[j],h.xi[j])); E1=cumt(1+A-2*th*r+2*abs(th)*w,l); J=cumt(S*np.exp(-E1),l); up=np.exp(E1)*(ei+J if ins[j] else J-np.interp(lg,l,J)); E2=cumt(1+A-2*th*r-2*abs(th)*w,l); J=cumt(S*np.exp(-E2),l); dn=np.exp(E2)*(np.interp(lg,l,J)-J); we=np.maximum(np.where((l>=lg)|ins[j],up,dn),0)
        return (B/x)*((-1+2*ka*c+P2*e+2*abs(ka)*wc+abs(P2)*we)*w+abs(2*ka*r-1)*wc+abs(P2*r-f('Tth'))*we),wc,we
    def gam(j,wr,wc,we): I=h.I[j]; x,B,th,ka,P2=X[j,I],F['B'][j,I],F['th'][j,I],F['ka'][j,I],F['P2'][j,I]; return B/x*(2*abs(ka)*wc+abs(P2)*we)+2*abs(th)*wr*sp[j]
    app=lambda M,j,z=1.:(lambda g:fac*(M[j,:N0].sum()*w0*np.exp(G[j])+(M[j,N0:N0+j+1]*wr[:j+1]*g).sum()+(M[j,N0+n+1:N0+n+2+j]*we_[:j+1]*g).sum()))(np.exp(G[j]-G[:j+1])); eta=lambda j:app(Kb,j) if ins[j] else 0.
    wr[0]=w[0]; wi[0]=fac*(Ka[1,:N0].sum()*w0+2*nu); R0,wc,we=rhs(0,a,w,wi[0],eta(0)); we_[0]=we[0]; g0=gam(0,wr[0],wi[0],we[0]); mx.append((w/om(X[0,a])).max()); cv=0.
    bad=lambda j:dict(ok=False,t=h.t[j],mx=np.array(mx)/w0)
    for j in range(n):
        a1=np.arange(h.I[j+1],h.K); s=a1[0]-a[0]; b=(w+dt/2*R0)[s:]; w1=(w+dt*R0)[s:]; G[j+1]=G[j]+dt*g0; wi[j+1]=wi[j]; we_[j+1]=we_[j]; conv=j+1==js
        for r in range(it+1):
            wr[j+1]=w1[0]; ci=app(Ka,j+1) if not conv else fac*0+wi[j]                        # at t_s the old representative ends; its last step uses the last values
            wi[j+1]=ci; ei=eta(j+1) if not conv else 0.
            if conv: g1=g0; R1=R0[s:]
            else: R1,wc,we=rhs(j+1,a1,w1,ci,ei); we_[j+1]=we[0]; g1=gam(j+1,w1[0],ci,we[0])
            G[j+1]=G[j]+dt/2*(g0+g1); w1=np.maximum(b+dt/2*R1,0)
            if not np.isfinite(w1).all() or w1.max()>1e3*max(1,om(h.xi[0]),om(1.)): return bad(j+1)
        if conv:                                              # change of representative
            wr[js]=w1[0]; we_[js]=we_[js-1]; mp,tp=h.pre['m'][a1],h.pre['tau'][a1]; rp=tp/mp; mh,rh=F['m'][js,a1],h.rho[js,a1]; tV,mV=F['tV'][js,a1],F['mV'][js,a1]; g=np.exp(G[js]-G[:js+1]); act=lambda row:(abs(row[:N0]).sum()*beta*oi*w0*np.exp(G[js])+(abs(row[N0:N0+js+1])*wr[:js+1]*g).sum()+(abs(row[N0+n+1:N0+n+2+js])*we_[:js+1]*g).sum()); a1_,bb=act(q.al[0]),act(q.al[1]); mu=np.exp(cumt(2*abs(F['th'][js,a1])*w1,np.log(X[js,a1])))-1; den=mh-mp*mu-bb*abs(mV)
            if (den<=0).any() or a1_>=1: return bad(js)
            w_old=w1; w1=(mp*(1+mu)*w1+abs(rp-rh)*mp*mu+bb*abs(tV-rh*mV))/den; cv=w1.max()/w_old.max(); G[js]-=np.log(1-a1_); h.cost=(bb,a1_); loss-=np.log(max(den[-1]/mh[-1],1e-9)); wr[js]=w1[0]; wi[js]=app(Ka,js); R1,wc,we=rhs(js,a1,w1,wi[js],eta(js)); g1=gam(js,w1[0],wi[js],we[0])
        w,a,R0,g0=w1,a1,R1,g1; x=X[j+1,a]; mx.append((w/om(np.maximum(x,h.xi[0]))).max())
        if not np.isfinite(mx[-1]) or mx[-1]>1e3: return bad(j+1)
        loss+=dt*(2*abs(F['ka'][j+1,-1])*wc[-1]+abs(F['P2'][j+1,-1])*we[-1])
    g=np.exp(G[n]-G); xc,E=q.end; E=abs(E); co=E[:,:N0].sum(1)*beta*oi*w0*np.exp(G[n])+E[:,N0:N0+n+1]@(wr*g)+E[:,N0+n+1:]@(we_*g); x=X[n,a]
    return dict(ok=True,w=w/om(x)/w0,x=x,mx=np.array(mx)/w0,out=(w/om(x)).max()/w0,cor=co.max()/w0/beta/oi,loss=loss,cv=cv,intw=np.trapezoid(abs(F['th'][n,a])*w,np.log(x)))
def ver2(h,q,w0,d=0.,nrm='1',beta=.5,fac=1.):
    om=(lambda x:np.asarray(x)**d) if nrm=='1' else (lambda x:(np.asarray(x)/h.xi[0])**d); r=wid2(h,q,w0,om,beta,fac); do,dc=defh(h,w0,beta,om); F,js=h.F,h.js; gr=(np.log(F['m'][js-1,-1]/F['m'][0,-1])+np.log(F['m'][h.n,-1]/h.pre['m'][-1])+np.log(h.pre['m'][-1]/F['m'][js-1,-1]))/h.H+h.lam
    if not r['ok']: return dict(ok=False,t=r['t'],do=do,dc=dc,close=False)
    r.update(do=do,dc=dc,K3=r['out']+do,K2=r['cor']+dc,rate=gr-r['loss']/h.H,mxx=r['mx'].max()); r['close']=r['K3']<1 and r['K2']<1 and r['rate']>1; return r
if __name__=='__main__':
    W=[float(v) for v in sys.argv[3].split(',')]; Ds=[float(v) for v in sys.argv[4].split(',')]; nrm=sys.argv[5] if len(sys.argv)>5 else '1'
    for a in sys.argv[1].split(','):
        nm,ref=a.split(':'); o=G(nm,3.,float(ref),START,gam=GAM); tf=tfront(o)
        for lam in sys.argv[2].split(','):
            try: h=H2(o,float(lam))
            except IndexError: print(a,'no switch time'); continue
            q=K2(h); s=h.t-tf; n=h.n; k=abs(q.Kc[:,q.N0:q.N0+n+1]).sum(1); e=abs(q.Ke[:,q.N0:q.N0+n+1]).sum(1); ke=abs(q.Kc[:,q.N0+n+1:]).sum(1); k0=abs(q.Kc[:,:q.N0]).sum(1)
            print('%-7s lam %s t_s-t_f %.2f | m^*>0 %s, min %.3f | maxima K_chi,rho %.3f at %.2f, K_chi,eta %.3f, K_eta,rho %.3f, K_0 (t>t0+.5) %.3f | change of representative: |b| %.3f'%(a,lam,s[h.js],h.ok,h.pmin,k.max(),s[k.argmax()],ke.max(),e.max(),k0[h.t>h.t[0]+.5].max(),abs(q.al[1][q.N0:]).sum()),flush=True)
            for d in Ds:
                for w0 in W:
                    v=ver2(h,q,w0,d,nrm); print('    delta %.2f w0 %-6g '%(d,w0)+('(K3) %.4f [defect %.4f] (K2) %.4f [%.4f] growth of the width %.2f (factor at t_s %.2f) rate %.3f int|theta|w %.1e %s'%(v['K3'],v['do'],v['K2'],v['dc'],v['mxx'],v['cv'],v['rate'],v['intw'],'closes' if v['close'] else 'FAILS') if v['ok'] else 'unbounded at t-t_f=%.2f [defects %.4f %.4f]'%(v['t']-tf,v['do'],v['dc'])),flush=True)
