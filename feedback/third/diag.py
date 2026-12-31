from dn import *; import sys
np.seterr(all='ignore'); np.set_printoptions(precision=2,linewidth=200)
f=sys.argv[1]; K,nt,ym,oC=int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5])
s=DN(K,nt,ymatch=ym,oC=oC)
if 'second' in f or 'thr' in f: c,H,_=from_two(s,f)
else:
    from refine3 import pad; u=np.load(f)['u']; u=pad(u,K); c,H=u[:-1],np.exp(u[-1])
print(f,sys.argv[2:],'amps',np.hypot(c[:K],c[K:])/np.hypot(c[0],c[K]))
w1,w2=s.lines(c,H); u=np.r_[c,np.log(H)]; n=len(u); U=u[:,None]+np.c_[np.zeros(n),1e-6*np.eye(n)]; R,inf=s.res(U,w1,w2); r=R[:,0]; J=(R[:,1:]-r[:,None])/1e-6
_,S,V=np.linalg.svd(np.vstack([J,np.r_[s.tangent(c),0]]),full_matrices=False); UU=_; g=UU.T@np.r_[r,0]
print('res %.2e'%np.linalg.norm(r),'w',w1,w2,'a',inf[0]['am'],'last %.1e'%inf[0]['last'],'\nsv',S,'\nstep comps',g/S,'\nunreachable res %.1e'%np.linalg.norm(r-UU[:-1]@g)); print('residual profile',r*np.sqrt(nt))
Y=s.march(c[:,None],np.array([H]),[w2],keep=True); L=[q[1][...,0] for q in Y]; print('max mu',max((1-q[4]/q[3]).max() for q in L),'X_C',inf[0]['XC'].min(),inf[0]['XC'].max(),'a range',inf[0]['a'].min(),inf[0]['a'].max())
for w,q in Y[::len(Y)//10]:
    z=np.abs(np.fft.fft(q[:,:,0]*np.exp(-1j*np.pi*s.tau),axis=1)) if 0 else None; h=np.abs(np.fft.fft(q[1,:,0]*np.exp(-1j*np.pi*s.tau))); g_=np.abs(np.fft.fft(q[3,:,0])); print('  w %.1f'%w,'tail of h %.1e, of g %.1e'%(h[nt//3:2*nt//3].max()/h.max(),g_[nt//3:2*nt//3].max()/g_.max()))
