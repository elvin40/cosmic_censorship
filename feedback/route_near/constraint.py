"""u-theta Einstein equation (never used by the evolution) on the leading mode. args: sol M steps kind-l index"""
from near import *; from sub import leading
n,M,st,l=map(int,sys.argv[1:5]); o=Op(n,M); Y=halfmap(o,'polar',l,st,HERE+'/data/map_%d_polar%d_M%d_s%d.npz'%(n,l,M,st)); L=l*(l+1)
w,v=np.linalg.eig(Y); tail=[abs(np.concatenate([o.Vi@q for q in np.split(v[:,i],2)]).reshape(2,-1)[:,-M//4:]).max()/abs(v[:,i]).max() for i in range(len(w))]
tgt=[i for i in np.argsort(-abs(w)) if tail[i]<1e-5 and w[i].imag>=0]; i=tgt[int(sys.argv[5])]; print('mode rate %.5f phase/pi %.4f'%(np.log(abs(w[i]))/o.H,np.angle(w[i])/np.pi)); y=v[:,i].copy(); y[:M]*=1
expr=compile(open(HERE+'/data/uth.txt').read(),'e','eval')
def fields(t,y):
    q=o.at(t); I=np.eye(M); D=q['D']; x,G,B,ww,m=[q[k] for k in 'xGBwm']; S=lambda n,R:np.linalg.solve(x[:,None]*D+n*I,R); f,k=y[:M],y[M:]; P=S(l+1,f); J=S(l+1,k); Bh=S(l+1,ww*(f-P)); R=x*(2*ww*(f-P)-4*Bh+4*ww*P)-(1-L/2)*(k-J); Q=S(l+2,R); U=S(l-1,G*Q); Sv=(2+L)*G*x*Bh-L/2*(4*U+G*Q)+L*(L-2)/4*G*J; Vh=S(l+1,Sv)
    ph=np.linalg.solve(D,ww) if 0 else None
    return q,dict(p=x**l*P,J=x**l*J,b=x**(l+1)*Bh,U=x**(l-1)*U,v=x**(l+1)*Vh)
s3=np.sqrt(3)/6
def step(y,t,dt): a,b=[o.A(o.at(t+(.5+q)*dt),'polar',l) for q in (-s3,s3)]; return expmv(dt/2*(a+b)+np.sqrt(3)/12*dt*dt*(b@a-a@b))@y
N=200; t0=0.; out=[]
for j in range(1,N+1):
    y=step(y,t0,1/N); t0+=1/N
    if j%40: continue
    d=4e-4; ys={0:y}; ys[1]=step(y,t0,d); ys[-1]=step(y,t0,-d); ys[2]=step(ys[1],t0+d,d); ys[-2]=step(ys[-1],t0-d,-d); Z={a:fields(t0+a*d,ys[a]) for a in ys}; q=Z[0][0]; D=q['D']; x=q['x']; W=np.interp(t0%1,np.arange(o.nt)/o.nt,o.b['W']) if np.ptp(o.b['W'])==0 else None; c=o.H*float(np.real(np.exp(2j*np.pi*o.k*t0)@o.f['W']))
    dt=lambda k,sub:(sub(-2)[k]-8*sub(-1)[k]+8*sub(1)[k]-sub(2)[k])/(12*d*c)
    xt=q['xt']; tx=lambda k,s_,F:dt(k,s_)-xt*(D@F)                       # d/dt at fixed x from d/dt at fixed sg
    pf=lambda a:Z[a][1]; bg=lambda a:dict(be=.5*np.log(Z[a][0]['G']),V=Z[a][0]['x']*Z[a][0]['B'],w=Z[a][0]['w'])
    env=dict(L=L,r=x,exp=np.exp); wt=dict(p=0,J=0,b=0,U=-1,v=1,be=0,V=1)
    for nm in ('p','J','b','U','v','be','V'):
        s_=pf if nm in 'pJbUv' and nm!='be' else bg; F=s_(0)[nm]; env[nm]=F; Fr=D@F; env[nm+'_r']=Fr; env[nm+'_rr']=D@Fr; Ft=tx(nm,s_,F); env[nm+'_u']=.5*(Ft-wt[nm]*F+x*Fr); Frt=D@Ft; Fur=.5*(Frt-(wt[nm]-1)*Fr+x*(D@Fr)); env[nm+'_ur']=env[nm+'_ru']=Fur
    wv=bg(0)['w']; env['ph_r']=wv; env['ph_rr']=D@wv; hh=x*x*wv                       # phi_u at fixed r from the wave equation: phi_ur=(r V phi_r)_r/(2r^2)-phi_u/r
    pr=(np.linalg.solve(x[:,None]*D+np.eye(M),D@(x*x*q['B']*wv)/2/1)); env['ph_u']=pr   # (r phi_u)_r = (r V phi_r)_r/(2 r)
    env['ph_u']=np.linalg.solve(x[:,None]*D+np.eye(M),(D@(x*x*q['B']*wv))/(2*x)); env['ph_ur']=env['ph_ru']=D@env['ph_u']
    tot=eval(expr,env); import ast; tree=ast.parse(open(HERE+'/data/uth.txt').read(),mode='eval').body; T=[]
    def walk(e):
        if isinstance(e,ast.BinOp) and isinstance(e.op,(ast.Add,ast.Sub)): walk(e.left); walk(e.right)
        else: T.append(np.abs(eval(compile(ast.Expression(e),'t','eval'),env)*np.ones(M)))
    walk(tree); jj=(x>.05)&(x<.999); out.append((abs(tot)[jj]/np.max(T,axis=0)[jj]).max())
print('u-theta equation, max over 0.05<x<1 of |residual|/largest term, at 5 times:',['%.1e'%z for z in out])
