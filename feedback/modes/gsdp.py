"""General search engine, polar sector, one L (NUMERICAL). States scaled by powers of s; the weight Om acts on jets of F,X up to order k and optionally on F,X,B,y,u,V themselves (ext=1);
then their time derivatives are extra states with their own equations along the cone. All coefficient functions are Chebyshev samples on sc."""
from polar import *
import cvxpy as cp, sys, time
BR=('bp','np'); NC=64
yc=np.cos(np.pi*(np.arange(NC)+.5)/NC); sc=(1+yc)/2; VI=np.linalg.inv(Ch.chebvander(yc,NC-1)); DV=sc[:,None]*np.array([2*Ch.chebval(yc,Ch.chebder(c)) for c in np.eye(NC)]).T@VI
dth=lambda f:np.einsum('kj,...j->...k',DV,f)
def grid(ns): return (1-np.cos(np.pi*(np.arange(ns)+.5)/ns))/2
def bgt(sg,h=1e-3):
    g=[bg(sg+i*h,sc) for i in (-2,-1,0,1,2)]; f=lambda k:np.array([x[k] for x in g]); D=np.array([1,-8,0,8,-1])/(12*h)/mu; o={}
    be=f(BR[0]); n=f(BR[1])/be
    for nm,v in (('q',f('q')),('mh',f('mh')),('be',be),('n',n)): o[nm]=v[2]; o[nm+'t']=D@v
    return o
class Model:
    """raw linear forms: a form is an array (nstate+2,NC) in the RAW variables divided by s^e : value = s^e * form.Z , Z scaled states+inputs"""
    def __init__(m,L,sg,k=3,ext=0,g=None):
        g=g or bgt(sg); m.k=k; q,mh,be,n=[g[x] for x in ('q','mh','be','n')]; names=['F%d'%i for i in range(k)]+['X%d'%i for i in range(k)]+list('ByuV')+(['PF','PX','Bt','yt','ut','Vt'] if ext else []); m.names=names; N=len(names); m.N=N; one=np.ones(NC)
        I={nm:np.eye(N+2)[i][:,None]*one for i,nm in enumerate(names)}; I['F%d'%k]=np.eye(N+2)[N][:,None]*one; I['X%d'%k]=np.eye(N+2)[N+1][:,None]*one; m.I=I
        # Z_Fi = F^(i)/s^(k-i) ; others /s^k ; PF=Phi/s^(k-1)... (Phi_s=s^(k-2) c Z)
        F,F1,X,X1,B,y,u,V=[I[a] for a in ('F0','F1','X0','X1','B','y','u','V')]; dF=F1-be*F; dX=X1-be*X
        def cons(n,be,q,dF,dX,F,X,B,y,u,V):
            return n*dF, 2*n*dF-(1-L/2)*dX+4*be*n*F, q/2*y, q/2*((2+L)*B+L*(L-2)/4*X)-2*L*be*u-L/4*q*y
        a=cons(n,be,q,dF,dX,F,X,B,y,u,V); sB=be*B+a[0]; sy=-be*y+a[1]-4*be*B; su=(1+be)*u+a[2]; sV=(1-be)*V+a[3]; bn=be*n
        S={}                                                    # s d/ds of the scaled states
        for h in 'FX':
            for i in range(k): S['%s%d'%(h,i)]=I['%s%d'%(h,i+1)]-(k-i)*I['%s%d'%(h,i)]
        S['B'],S['y'],S['u'],S['V']=sB-k*B,sy-k*y,su-k*u,sV-k*V
        cF=-(q/4)*(L+mh)*F+.5*((2*be-1)*n*V+n*sV+dth(n)*V-bn*V)+L/2*bn*u; cX=-(q/4)*mh*X+q*B-2*be*u-q/2*y
        m.S=S; m.c=[None,np.array([cF,cX])]
        if ext:
            bt,nt,qt,mt=[g[x+'t'] for x in ('be','n','q','mh')]; S['PF']=cF-(k-1)*I['PF']; S['PX']=cX-(k-1)*I['PX']; s=sc
            # Ft/s^(k-1) = (1-s)F1+s p0 F+PF ; s Ft'/s^(k-1)... use forms at level s^(k-1)
            Ft={h:(1-s)*I[h+'1']+s*P0*I[h+'0']+I['P'+h] for h in 'FX'}; Ftp={h:(1-s)*I[h+'2']+s*(P0-1)*I[h+'1']+c for h,c in (('F',cF),('X',cX))}      # s*(F_t)'/s^(k-1)
            dFt=Ftp['F']-be*Ft['F']-s*bt*F; dXt=Ftp['X']-be*Ft['X']-s*bt*X; Bt,yt,ut,Vt=[I[a] for a in ('Bt','yt','ut','Vt')]                              # Bt etc: value/s^(k-1)
            S['Bt']=be*Bt+s*bt*B+n*dFt+s*nt*dF-(k-1)*Bt
            S['yt']=-be*yt-s*bt*y+2*n*dFt+2*s*nt*dF-(1-L/2)*dXt+4*bn*Ft['F']+4*s*(bt*n+be*nt)*F-4*be*Bt-4*s*bt*B-(k-1)*yt
            S['ut']=(1+be)*ut+s*bt*u+q/2*yt+s*qt/2*y-(k-1)*ut
            S['Vt']=(1-be)*Vt-s*bt*V+q/2*((2+L)*Bt+L*(L-2)/4*Ft['X'])+s*qt/2*((2+L)*B+L*(L-2)/4*X)-2*L*(be*ut+s*bt*u)-L/4*(q*yt+s*qt*y)-(k-1)*Vt
            m.Ft=Ft; m.dtS={'F0':Ft['F'],'X0':Ft['X'],'B':Bt,'y':yt,'u':ut,'V':Vt}
        m.A=np.array([S[x] for x in names])                      # (N,N+2,NC)
        # F^(j)_t = (1-s)F^(j+1)+(p0-j)F^(j)+s^(k-1-j) c_j Z ; c_{j+1}=(k-1-j) c_j+s c_j' , c_1 = Phi_s/s^(k-2)
        for j in range(1,k):
            c=m.c[j]; d=(k-1-j)*c+dth(c)+np.einsum('iak,abk->ibk',c[:,:N],m.A)
            m.c.append(d)
        assert abs(m.c[k-1][:,N:]).max()<1e-9 and (k<2 or 1)
class Prob:
    def __init__(P,l,k=3,ext=0,nh=0,dw=6,dk=8,nsg=1,ns=16,sg0=0.,lam=0.,wmax=1e2,thmax=1.,L=None,gmod=None):
        L=l*(l+1) if L is None else L; s=np.r_[grid(ns),1.]; y=2*s-1; nn=len(s); V=Ch.chebvander(y,dw); Vd=np.array([Ch.chebval(y,Ch.chebder(c)*2) if dw else 0*y for c in np.eye(dw+1)]).T; Vk=Ch.chebvander(y,dk); Vkd=np.array([s*Ch.chebval(y,Ch.chebder(c)*2) for c in np.eye(dk+1)]).T
        La=max(L/12.,1.); lev={'B':-k/2,'y':-(k-2)/2,'u':-(k-1)/2,'V':-(k-3)/2,'PF':-(k-1)/2,'PX':-(k-1)/2,'Bt':-(k-1)/2,'yt':-(k-3)/2,'ut':-(k-2)/2,'Vt':-(k-4)/2}
        for h in 'FX':
            for i in range(k+1): lev['%s%d'%(h,i)]=-(k-i)/2
        jn=['F%d'%i for i in range(1,k+1)]+['X%d'%i for i in range(1,k+1)]+(['F0','X0','B','y','u','V'] if ext else []); nj=len(jn); JU=[(i,j) for i in range(nj) for j in range(i,nj)]
        sgn=lambda a:0 if a[0] in 'FV' and a!='V' or a=='F' else 0
        odd={a:(1 if a[0]=='F' else 0) for a in jn}; par=[odd[jn[i]]==odd[jn[j]] for i,j in JU]; order=[int(a[1]) if a[0] in 'FX' else 0 for a in jn]
        pw=[(k-o if o else 1) for o in order]; hd=list(range(nh+1)); ho=[h+.5 for h in range(max(nh,1))]
        def tr(sg,hs):
            a=[];b=[]
            for h in hs:
                if h==0: a.append(1.);b.append(0.)
                else: a+=[np.cos(h*sg),np.sin(h*sg)]; b+=[-h*np.sin(h*sg),h*np.cos(h*sg)]
            return np.array(a),np.array(b)
        w=[cp.Variable((dw+1,2*nh+1 if p else 2*len(ho))) for p in par]; e=np.array([La**-(lev[jn[i]]+lev[jn[j]]) for i,j in JU]); th=cp.Variable(); con=[th<=thmax]; ks=[]; p2=2*(P0+lam)
        EJ=np.array([((np.outer(np.eye(nj)[i],np.eye(nj)[j])+np.outer(np.eye(nj)[j],np.eye(nj)[i]))/2).ravel() for i,j in JU])
        for a_ in range(nsg):
            sg=sg0+2*np.pi*a_/nsg; g=bgt(sg); g=gmod(g) if gmod else g; m=Model(L,sg,k,ext,g); N=m.N; IU=[(i,j) for i in range(N) for j in range(i,N)]; ks_=cp.Variable((dk+1,len(IU))); ks.append(ks_)
            lv=np.array([lev[a] for a in m.names]); Sst=La**lv; SM=np.diag(np.r_[Sst,1,1]); ksc=np.array([1/(Sst[i]*Sst[j]) for i,j in IU]); EY=np.array([((np.outer(np.eye(N)[i],np.eye(N)[j])+np.outer(np.eye(N)[j],np.eye(N)[i]))/2).ravel() for i,j in IU])
            itp=lambda a:np.einsum('...k,km->...m',a@VI.T,Ch.chebvander(y,NC-1).T); A=itp(m.A); c=[None]+[itp(q) for q in m.c[1:]]; dt=itp(np.array([m.dtS[a] for a in ('F0','X0','B','y','u','V')])) if ext else None
            (ta,tb),(oa,ob)=tr(sg,hd),tr(sg,ho); cat=lambda M,x,y_:cp.hstack([cp.reshape(ee*(M@(cc@(x if p else y_))),(nn,1),order='C') for cc,ee,p in zip(w,e,par)])
            W=cat(V,ta,oa); dW=cat(Vd,ta,oa); tW=cat(V,tb,ob)/mu; both=np.array([order[i]>0 and order[j]>0 for i,j in JU],float)
            R=cp.multiply(W,both*(1+p2-np.array([order[i]+order[j] for i,j in JU]))[None,:]) -cp.multiply(np.outer(1-s,both),dW)+tW
            Kv=(Vk@ks_)@np.diag(ksc); Kd=(Vkd@ks_)@np.diag(ksc); PY=np.eye(N+2)[:N]
            for i in range(nn):
                si=s[i]; J=np.zeros((nj,N+2)); T=np.zeros((nj,N+2))                      # j = s^pw-scaled rows ; T=(time derivative of j without transport)*s/s^...
                for a,nm in enumerate(jn):
                    J[a]=m.I[nm][:,0]*si**pw[a]
                    if order[a]: T[a]=c[order[a]][0 if nm[0]=='F' else 1][:,i]*si**(k-order[a])
                    else: T[a]=dt[a-2*k][:,i]*si**(pw[a])                                 # j=value/s^(k-1); jt=Zt ... jt*s
                    # for jets: density (1/s)*[s*rate*j j + 2 j T]; for ext: j=s*Z, j_t=Zt (level k-1)= dt, so s*j_t = s*dt
                if ext:
                    # mixed terms jet x ext: transport of the jet is not integrated: add explicitly (1-s)F^(o+1)+(p0-o)F^(o)
                    Tm=T.copy()
                    for a,nm in enumerate(jn):
                        if order[a]:
                            o=order[a]; hi=None if o==k else m.I[nm[0]+str(o+1)][:,0]*si**(k-o-1)
                            Tm[a]=T[a]+si*((P0+lam-o)*J[a]+(0 if hi is None else (1-si)*hi))
                Om=cp.reshape(W[i]@EJ,(nj,nj),order='C'); Rm=cp.reshape(R[i]@EJ,(nj,nj),order='C'); Kk=cp.reshape(Kv[i]@EY,(N,N),order='C'); Kp=cp.reshape(Kd[i]@EY,(N,N),order='C')
                if ext:
                    B1=np.array([[1. if (order[x]>0)==(order[z]>0) else 0. for z in range(nj)] for x in range(nj)]); Ux=J.T@cp.multiply(Om,B1)@T+J.T@cp.multiply(Om,1-B1)@Tm
                    con+=[Om[2*k:,k-1]==0,Om[2*k:,2*k-1]==0]
                else: Ux=J.T@Om@T
                U=Ux+PY.T@Kk@A[:,:,i]; Mx=SM@(U+U.T+si*J.T@Rm@J+PY.T@Kp@PY)@SM
                Zs=np.diag([La**lev[a]*si**p for a,p in zip(jn,pw)]); tgt=np.zeros((nj,nj)); tgt[k-1,k-1]=tgt[2*k-1,2*k-1]=1; CI=np.diag(np.r_[np.ones(N),np.ones(2)/np.sqrt(si)]); con+=[CI@(Mx+Mx.T)@CI/2+th*np.diag(np.r_[si*np.ones(N),1,1])<<0, Zs@Om@Zs>>th*tgt]
            con+=[np.diag(Sst)@(Kk+Kk.T)@np.diag(Sst)>>0]
        con+=[cp.norm_inf(x)<=wmax for x in w]; P.pr=cp.Problem(cp.Maximize(th),con); P.th,P.w,P.ks,P.jn,P.JU=th,w,ks,jn,JU
    def solve(P,verb=False,it=150):
        try: P.pr.solve(solver=cp.CLARABEL,verbose=verb,max_iter=it)
        except Exception as ex: return 'fail '+str(ex)[:50],np.nan
        return P.pr.status,(np.nan if P.th.value is None else float(P.th.value))
if __name__=='__main__':
    kw=dict(a.split('=') for a in sys.argv[1:]); kw={a:(float(b) if a in('sg0','lam','wmax','thmax') else int(b)) for a,b in kw.items()}
    t=time.time(); P=Prob(**kw); r=P.solve(); print(kw,*r,'%.0fs'%(time.time()-t),flush=True)
