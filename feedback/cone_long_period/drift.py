"""Drift solutions: start from the stored files (rising/st, stable_naked/sol, index/sol), Newton iteration in double-double with free drift c0. usage: drift.py source out ne k eps N q"""
from ddsolve import *; from scipy.interpolate import make_interp_spline as mis
SRC={'(2,1)':'rising/st/e28f','(3,1)':'stable_naked/sol/d3b','(4,1)':'stable_naked/sol/d4b','(3,2)':'stable_naked/sol/d2c','(5,1)':'index/sol/last_s51_81','(6,1)':'index/sol/last_s61_113'}
def start_d(nm,n):
    z=np.load(D0+'/../'+SRC[nm]+'.npz'); H=float(z['P']); nt=len(z['h']); k=np.fft.fftfreq(nt,1/nt); w=np.fft.fft(z['W'])/nt; k0=k.copy(); k0[0]=1; g=w/(2j*np.pi*k0); g[0]=0; t=np.arange(nt)/nt+np.real(np.fft.ifft(g)*nt)-np.real(g.sum())
    if 'ne' in z.files: s=full.S(nt,int(z['ne']),int(z['k']),.04,W=z['W'],X1=1.04); ev=s.ev; x=s.x
    else:                                                                                        # element grid not stored: identify it from the nodes
        m=len(z['x'])-1; s=next(s for k in range(6,20) if m%(k-1)==0 for e in (.02,.03,.04,.05,.06,.08,.1) for s in [full.S(nt,m//(k-1),k,e,W=z['W'],X1=1.04)] if abs(s.x-z['x']).max()<1e-9); ev=s.ev; x=s.x
    assert abs(x-z['x']).max()<1e-9; u=z['h']; f=mis(np.r_[t-1,t,t+1,t+2],np.vstack([u]*4),k=7,axis=0); sig=n.sig(); c0=float(z['kap'])*H; h=(f(sig)+c0*sig[:,None])@ev(n.x).T; return np.stack([(h-h[0,0]).reshape(n.N,n.q+1,n.nx)]*2,-1)*[1,0],[H,0.],[c0,0.]
if __name__=='__main__':
    a=sys.argv; ne,k,eps,N,q=int(a[3]),int(a[4]),float(a[5]),int(a[6]),int(a[7]); f=D0+'/st/'+a[2]; src=a[2] if os.path.exists(f+'.npz') else a[1]
    if src in SRC: n=DDSol(ne,k,eps,N,q); h,H,c0=start_d(src,n)
    else:
        z=np.load(D0+'/st/'+src+'.npz'); s0,h0,H=load(D0+'/st/'+src); sb=z['sb'] if src==a[2] else mesh(s0,h0,N)
        if src==a[2] and bool(z['ok']): n=Sol(ne,k,eps,N,q,sb); report(a[2],n,h0,H,1.); sys.exit()
        n=DDSol(ne,k,eps,N,q,sb); h,H=start(src,n); c0=[float(z['c0']),float(z['c0l'])]
    h,H,ok=n.newton(h,H,1.,c0,out=f); print('converged',ok,'c0/P %.9f'%(n.c0[0]/H[0])); report(a[1]+' '+a[2],n,h[...,0],H[0],1.)
