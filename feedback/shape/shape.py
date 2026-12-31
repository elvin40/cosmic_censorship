"""Shape of a polar mode (l>=2) and constraint residual. args: sol M steps l index [k m]
Eigenvector from the H^k-orthogonal compression (degree < m), so it carries no grid noise. Evolved over one half period.
 zeta(t): quasi-periodic solution of zeta_t=(1-B_x)zeta-dB on C (displacement of the past cone, relative to r_C). J: traceless shear.
 eps=zeta+L J/4 on C: r^2 dK=(L-2) eps Y, so the section is isometric to the surface R=r_C(1+eps Y) in flat space. l=2,m=0: eps>0 prolate, eps<0 oblate.
 Constraint: u-theta Einstein equation, never used by the evolution. Residual / largest term, (a) maximum norm over 0.05<x<1 of both, (b) L2 in x."""
import sys,os,json,ast; sys.dont_write_bytecode=True
A_=sys.argv[1:]; from rates import *
n,M,st,l,ix=map(int,A_[:5]); k=int(A_[5]) if len(A_)>5 else 2; m=int(A_[6]) if len(A_)>6 else int(.55*M); o=Op(n,M); L=l*(l+1); Y=get(o,n,M,st,'polar',l)
Cm,b=compress(o,Y,l,k,m); w,v=np.linalg.eig(Cm); q=[i for i in np.argsort(-abs(w)) if w[i].imag>-1e-12]; z=w[q[ix]]; vv=v[:,q[ix]]
# basis change: coefficients c with R c = vv (same matrix R as in compress)
def Rmat(m):
    qn,wq=np.polynomial.legendre.leggauss(M+l+k+10); s=(qn+1)/2; Vq=Ch.chebvander(qn,M-1); x=Vq@(o.Vi@np.real(np.exp(2j*np.pi*o.k*0.)@o.f['x'])); dk=Vq[:,:M-k]@(Ch.chebder(np.eye(M),k)*2.**k); sc=C0*WD**k/max(1,np.prod(np.arange(1,k+1)))
    W=np.vstack([(np.sqrt(wq/2)*x**l)[:,None]*Vq,(sc*np.sqrt(wq/2)*np.exp(-(s/WD)**2))[:,None]*dk]); return np.linalg.qr(W,mode='r')[:m,:m]
R=Rmat(m); yc=np.concatenate([o.V[:,:m]@np.linalg.solve(R,q) for q in np.split(vv,2)]); w2,v2=np.linalg.eig(Y); i2=np.argmin(abs(np.log(w2/z))); zc=z; z=w2[i2]; y=v2[:,i2]      # full-grid eigenvector next to the mode of the compressed map
xl=np.tile(o.at(0.)['x']**l,2); al=(np.conj(yc*xl)@(y*xl))/np.linalg.norm(yc*xl)**2; print('distance of the two eigenvectors, weight x^l: %.1e, rates %+.5f %+.5f'%(np.linalg.norm((y-al*yc)*xl)/np.linalg.norm(y*xl),np.log(abs(zc))/o.H,np.log(abs(z))/o.H)); y=y/abs(y).max(); chk=np.linalg.norm(Y@y-z*y)/np.linalg.norm(z*y)
print('sol',n%100,'polar l',l,'M',M,'mode rate %+.5f phase/pi %.4f residual of the eigenvector %.1e'%(np.log(abs(z))/o.H,abs(np.angle(z))/np.pi,chk),flush=True)
src=open(RN+'/data/uth.txt').read(); expr=compile(src,'e','eval')
Sf=lambda q,nn,R:np.linalg.solve(q['x'][:,None]*q['D']+nn*np.eye(M),R)
def fields(t,y):
    q=o.at(t); x,G,ww=q['x'],q['G'],q['w']; f,kk=y[:M],y[M:]; P=Sf(q,l+1,f); J=Sf(q,l+1,kk); Bh=Sf(q,l+1,ww*(f-P)); R=x*(2*ww*(f-P)-4*Bh+4*ww*P)-(1-L/2)*(kk-J); Q=Sf(q,l+2,R); U=Sf(q,l-1,G*Q)*float(os.environ.get('UF','1')); Sv=(2+L)*G*x*Bh-L/2*(4*U+G*Q)+L*(L-2)/4*G*J; Vh=Sf(q,l+1,Sv)
    return q,dict(p=x**l*P,J=x**l*J,b=x**(l+1)*Bh,U=x**(l-1)*U,v=x**(l+1)*Vh)
s3=np.sqrt(3)/6
def step(y,t,dt): a,b=[o.A(o.at(t+(.5+q)*dt),'polar',l) for q in (-s3,s3)]; return expmv(dt/2*(a+b)+np.sqrt(3)/12*dt*dt*(b@a-a@b))@y
wt=dict(p=0,J=0,b=0,U=-1,v=1,be=0,V=1); T=[]
def terms(e): return terms(e.left)+terms(e.right) if isinstance(e,ast.BinOp) and isinstance(e.op,(ast.Add,ast.Sub)) else [compile(ast.Expression(e),'t','eval')]
TT=terms(ast.parse(src,mode='eval').body)
def residual(t0,y,d=3e-4):
    ys={0:y}; ys[1]=step(y,t0,d); ys[-1]=step(y,t0,-d); ys[2]=step(ys[1],t0+d,d); ys[-2]=step(ys[-1],t0-d,-d); Z={a:fields(t0+a*d,ys[a]) for a in ys}; q=Z[0][0]; D,x=q['D'],q['x']; c=o.H*q['W']; xt=q['xt']
    bg=lambda a:dict(be=.5*np.log(Z[a][0]['G']),V=Z[a][0]['x']*Z[a][0]['B']); env=dict(L=L,r=x,exp=np.exp)
    for nm in ('p','J','b','U','v','be','V'):
        s_=(lambda a:bg(a)) if nm in ('be','V') else (lambda a:Z[a][1]); F=s_(0)[nm]; Fr=D@F; Ft=(s_(-2)[nm]-8*s_(-1)[nm]+8*s_(1)[nm]-s_(2)[nm])/(12*d*c)-xt*Fr; env[nm]=F; env[nm+'_r']=Fr; env[nm+'_rr']=D@Fr; env[nm+'_u']=.5*(Ft-wt[nm]*F+x*Fr); env[nm+'_ur']=env[nm+'_ru']=.5*(D@Ft-(wt[nm]-1)*Fr+x*(D@Fr))
    wv=q['w']; env['ph_r']=wv; env['ph_u']=np.linalg.solve(x[:,None]*D+np.eye(M),(D@(x*x*q['B']*wv))/(2*x)); 
    tot=eval(expr,env); S=np.array([abs(eval(t,env)*np.ones(M)) for t in TT]).max(0); j=(x>.05)&(x<=1); wx=abs(q['xs'])[j]*np.gradient(o.sg)[j]
    return abs(tot[j]).max()/S[j].max(),np.sqrt((abs(tot[j])**2*wx).sum()/(S[j]**2*wx).sum()),(abs(tot[j])/S[j]).max()
N=st; ev=[]; rs=[]
for j in range(N+1):
    q,F=fields(j/N,y); ev.append((j/N,q['W'],q['m'][0],F['v'][0],F['J'][0],F['p'][0],Sf(q,l+1,y[:M])[-1],Sf(q,l+1,y[M:])[-1]))
    if j%(N//20)==N//40: rs.append(residual(j/N,y))
    if j<N: y=step(y,j/N,1/N)
rs=np.array(rs); print('  u-theta residual over 20 times: max-norm ratio: max %.1e median %.1e | L2 ratio: max %.1e median %.1e | pointwise ratio: max %.1e median %.1e'%tuple(f(rs[:,i]) for i in range(3) for f in (np.max,np.median)),flush=True)
E=np.array(ev); tau,W,a,dB,J,p,P0,J0=E.T; W=W.real; a=a.real; lam=np.log(z)  # multiplier per half period of (J,v): z ; of p: -z
# zeta over one half period: zeta(1)=e^{I(1)}(zeta0-int e^{-I} dB H W) = z zeta0
c=o.H*W; g=(1-a)*c; I=np.r_[0,np.cumsum((g[1:]+g[:-1])/2)/N]; f=np.exp(-I)*dB*c; K=np.r_[0,np.cumsum((f[1:]+f[:-1])/2)/N]; z0=np.exp(I[-1])*K[-1]/(np.exp(I[-1])-z); ze=np.exp(I)*(z0-K); eps=ze+L*J/4
t=np.r_[0,np.cumsum((c[1:]+c[:-1])/2)/N]; r=np.log(abs(z))/o.H
# long record: 12 half periods, growth removed
nn=12; X={q:np.concatenate([np.real(z**i*s[:-1])*np.exp(-r*(t[:-1]+i*o.H)) for i in range(nn)]) for q,s in dict(eps=eps,zeta=ze,shear=L*J/4).items()}; X['phi']=np.concatenate([np.real((-z)**i*p[:-1])*np.exp(-r*(t[:-1]+i*o.H)) for i in range(nn)]); X['phic']=np.concatenate([np.real((-z)**i*P0[:-1])*np.exp(-r*(t[:-1]+i*o.H)) for i in range(nn)])
e=X['eps']; sc=int((np.diff(np.sign(e))!=0).sum()); rms=lambda q:np.sqrt((q**2).mean())
print('  section of C: rms eps : cone displacement zeta : shear part L J/4 : field p = 1 : %.3f : %.3f : %.3f ; sign changes of eps per period %.2f ; fraction of t with eps>0 %.2f ; corr(eps,shear) %+.2f corr(eps,zeta) %+.2f'%(rms(X['zeta'])/rms(e),rms(X['shear'])/rms(e),rms(X['phi'])/rms(e),sc/nn*2,(e>0).mean(),np.corrcoef(e,X['shear'])[0,1],np.corrcoef(e,X['zeta'])[0,1]),flush=True)
open(HERE+'/shape.jsonl','a').write(json.dumps(dict(sol=n%100,M=M,l=l,rate=float(r),phase=float(abs(np.angle(z))/np.pi),eigres=float(chk),res=rs.tolist(),rms={q:float(rms(s)/rms(e)) for q,s in X.items()},signs=sc/nn*2))+'\n'); np.savez_compressed(HERE+'/data/shape_%d_l%d_i%d_M%d.npz'%(n,l,ix,M),t=t,eps=eps,zeta=ze,J=J,p=p,z=z)
