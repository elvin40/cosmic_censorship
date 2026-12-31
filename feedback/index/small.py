"""Rates of a drift solution in [0,.6] by shift-invert on the collocation of second.py. small.py STATE.json NT NE K shifts out"""
import os,sys,json,time; D=os.path.dirname(os.path.abspath(__file__)); st=os.path.abspath(sys.argv[1]); os.chdir(D+'/../stable_naked'); sys.path.insert(0,'.')
from second import *; import scipy.sparse.linalg as sla
nt,ne,k=map(int,sys.argv[2:5]); u=np.array([z for z in json.load(open(st)) if 'u' in z][-1]['u']); t=time.time(); s,h,P,kp=sample(u,nt,ne,k); h,P,kp,_=newton(s,h,P,kp); a,am,fl,mu=cone(s,h,P,kp); np.savez('../index/sol/last_%s_%d.npz'%(os.path.basename(st).split('.')[0],nt),h=h,P=P,kap=kp,W=s.W,x=s.x,ne=ne,k=k)
print('%s flux id %.0e nt %d nx %d P %.6f k %.6f <a> %.6f e %.4f shift rate %.5f %.0fs'%(sys.argv[1],fl,nt,s.nx,P,kp,am,am/(1-am),1-am,time.time()-t),flush=True)
n=h.size; J=s.rhs(h,True)[1]; al=[]
for z0 in map(float,sys.argv[5].split(',')):
    M=np.asfortranarray(-np.kron(s.D1/P,np.eye(s.nx)))
    for i in range(nt): q=slice(i*s.nx,(i+1)*s.nx); M[q,q]+=J[i]
    M[np.arange(n),np.arange(n)]-=z0; lu=sl.lu_factor(M,overwrite_a=True,check_finite=False); w,V=sla.eigs(sla.LinearOperator((n,n),lambda v:sl.lu_solve(lu,v,check_finite=False)),k=16,which='LM',tol=1e-9); del lu,M; w=z0+1/w
    F=np.abs(np.fft.fft(V.reshape(nt,s.nx,-1),axis=0)).sum(1); hf=F[nt//3:nt-nt//3].sum(0)/F.sum(0); C=np.linalg.inv(np.cos(np.outer(np.arccos(2*s.z-1),np.arange(k)))); xt=np.array([max(abs((V[:,j].reshape(nt,-1)[:,e*(k-1):e*(k-1)+k]@C.T)[:,-2:]).max() for e in range(ne))/abs(V[:,j]).max() for j in range(len(w))])
    for z,b,c in sorted(zip(w,hf,xt),key=lambda q:-q[0].real):
        if abs(z.imag)<=np.pi/P*1.001 and c<.05 and b<.2: al.append(z); print('  shift %.2f: %.5f %+.5fi  time tail %.0e x tail %.0e'%(z0,z.real,z.imag,b,c),flush=True)
print('done %.0fs'%(time.time()-t),flush=True)
