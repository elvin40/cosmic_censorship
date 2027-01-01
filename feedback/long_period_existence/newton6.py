"""Newton iteration on a mesh with a prescribed resolution near C. bands.py shows: the residual at x>0.17 moves the solution by a factor 10^8 more than the residual in the core. So the elements for x>=xs are given by hand and are short.
usage: newton6.py start out ncore k eps N q maxit xs,x1,...,1   (resumes from out)"""
import sys,os; sys.dont_write_bytecode=True; E=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[E+'/../solution_6']
import ddsolve; from ddsolve import *; ddsolve.D0=E; D0=E   # copy of ../solution_6/newton6.py: states in the st/ of this folder
if __name__=='__main__':
    a=sys.argv; nc,k,eps,N,q,mx=int(a[3]),int(a[4]),float(a[5]),int(a[6]),int(a[7]),int(a[8]); xo=[float(v) for v in a[9].split(',')]; f=D0+'/st/'+a[2]
    if os.path.exists(f+'.npz'): z=np.load(f+'.npz'); sb,br=z['sb'],z['br']; src=a[2]
    else:
        s0,h0,_=load(D0+'/st/'+a[1]); src=a[1]; e=np.searchsorted(s0.x[::s0.k-1],xo[0]*.9); c=type('C',(),{})(); c.o=type('O',(),{})(); c.k,c.q,c.eps,c.ne,c.o.z,c.o.br=s0.k,s0.q,s0.eps,e,s0.o.z,s0.o.br[:e+1]
        Vi=np.linalg.inv(np.cos(np.outer(np.arccos(2*s0.o.z-1),np.arange(s0.k)))); t=np.array([abs(h0[:,1:,j*(s0.k-1):j*(s0.k-1)+s0.k]@Vi.T[:,12:14]).max() for j in range(e)]); b=s0.o.br[:e+1]; L=np.diff(b); m=np.maximum(t,1e-14)**(1/13)/L; m=np.maximum(m,.3*m.max()); g=np.r_[0,np.cumsum(m*L)]; r=np.interp(np.linspace(0,np.interp(np.arcsinh(xo[0]/s0.eps),b,g) if b[-1]>=np.arcsinh(xo[0]/s0.eps) else g[-1],nc+1),g,b)
        r[-1]=np.arcsinh(xo[0]/s0.eps); br=np.r_[np.arcsinh(s0.eps*np.sinh(r)/eps),np.arcsinh(np.array(xo[1:])/eps)]; sb=s0.sb if N==s0.N else mesh(s0,h0,N)
    n=DDSol(len(br)-1,k,eps,N,q,sb,br); print('elements end at x =',np.round(n.x[::k-1],5),'nx',n.nx,flush=True); h,H=start(src,n); h[1:,0]=h[:-1,-1]; h[0,0]=-h[-1,-1]; h,H,ok=n.newton(h,H,out=f,it=mx); print('converged',ok); report(a[2],n,h[...,0],H[0])
