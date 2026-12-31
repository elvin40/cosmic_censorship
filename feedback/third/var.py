"""third (or other) solution with other numerical choices. args: infile K xm nt_factor lines(old|new:ns:nk:dnfile) out"""
from to2 import *
f,K,xm,nf,l,out=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),sys.argv[5],sys.argv[6]
z=np.load(f); ln=z['ln']
if l.startswith('file:'): ln=np.load(l[5:])['ln']
elif l!='old': _,ns,nk,dn=l.split(':'); H,x,B,*_=reference(np.load(dn)['u']); x=np.maximum.accumulate(x,0); ln=lines(lambda i,X:np.interp(X,x[:,i],B[:,i]),H,ns=int(ns),nk=int(nk))
s=Two(K,ln=ln,xm=xm,nt=nf*K,**({'rtol':float(sys.argv[7])} if len(sys.argv)>7 else {})); v=Two(int(z['K'])).resample(z['u'],K)
a=np.hypot(v[:K],v[K:2*K]); print(sys.argv[1:],'center amps',a[::4]/a[0])
v,tr,ok=s.newton(v,it=14,maxstep=1.,save='sol/%s.npz'%out); np.savez('sol/%s.npz'%out,u=v,K=K,ln=ln,xm=xm); i=s.info(v); a=np.hypot(v[:K],v[K:2*K]); print('RESULT K',K,'xm',xm,'nt',s.nt,ok,'res %.2e'%tr[-1][0],{k:float('%.10g'%x) for k,x in i.items()},'\ncenter amps',a[::4]/a[0])
