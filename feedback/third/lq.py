"""quality of line families: smallest ratio of (B-x+x_t/H) to sg*B (must stay near 1), Chebyshev and Fourier tails"""
from to2 import *
import glob
def q(ln,x,B,H,nm):
    s=Two(32,ln=ln); n=s.nt; I=[int(round(t*1024)) for t in s.tau]
    for sg in (.005,.02,.05,.1,.2,.3,.4,.6,.8,.95): X,Xt,_=s.line(sg); X,Xt=X[:,0],Xt[:,0]; b=np.array([np.interp(X[i],x[:,I[i]],B[:,I[i]]) for i in range(n)]); r=(b-X+Xt/H)/(sg*b); print('  %s sg %.3f ratio %.3f..%.3f x %.4f..%.4f'%(nm,sg,r.min(),r.max(),X.min(),X.max()))
if __name__=='__main__':
    H,x,B,*_=reference(np.load('sol/E_12_K24.npz')['u']); x=np.maximum.accumulate(x,0); f=lambda i,X:np.interp(X,x[:,i],B[:,i])
    q(np.load('sol/T3_K32.npz')['ln'],x,B,H,'old')
    for ns,nk,m in ((128,80,1024),):
        ln=lines(f,H,ns=ns,nk=nk,m=512); print('tails',abs(ln)[-3:].max(),abs(ln)[:,-3:].max()); q(ln,x,B,H,'new'); np.savez('sol/lines3.npz',ln=ln)
