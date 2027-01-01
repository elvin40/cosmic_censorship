"""Newton step d=-J^-1 F split by the place of the residual: F*1(band) for bands in x (pairs of elements) and in time. Shows which part of the discretization error moves the solution. usage: bands.py state nbx nbt"""
from homo import *
nm,bx,bt=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); s0,h0,H=load(D0+'/st/'+nm); n=DDSol(s0.ne,s0.k,s0.eps,s0.N,s0.q,s0.sb,s0.br); h,_=start(nm,n); h[1:,0]=h[:-1,-1]; h[0,0]=-h[-1,-1]; F=Fst(n,h,H); print('residual rms %.2e max %.2e'%(np.sqrt((F**2).mean()),abs(F).max()))
ed=np.linspace(0,n.ne,bx+1).astype(int)*(n.k-1); et=np.linspace(0,n.N,bt+1).astype(int); ex=[]
for a,b in zip(ed,ed[1:]): f=0*F; f[:,:,a:b+(b==n.nx-1)]=F[:,:,a:b+(b==n.nx-1)]; ex.append(f)
for a,b in zip(et,et[1:]): f=0*F; f[a:b]=F[a:b]; ex.append(f)
n.c0=None; dh,dH,R,e=n.step(h,[H,0.],-1.,None,np.array(ex)); rm=lambda d:np.sqrt((d**2).mean()); print('whole step rms %.2e dH %.2e'%(rm(dh),dH),flush=True)
for (a,b),f,r in zip(zip(ed,ed[1:]),ex,e): print('x %.5f..%.5f |F| %.1e -> rms %.1e dH %+.1e cos %.3f'%(n.x[a],n.x[b],abs(f).max(),rm(r[0]),-r[1],-(r[0]*dh).mean()/rm(r[0])/rm(dh)))
for (a,b),f,r in zip(zip(et,et[1:]),ex[bx:],e[bx:]): print('t %.3f..%.3f |F| %.1e -> rms %.1e dH %+.1e'%(n.sb[a],n.sb[b],abs(f).max(),rm(r[0]),-r[1]))
