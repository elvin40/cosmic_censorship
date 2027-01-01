"""Uniqueness near solution 6. The term (G-B)theta/x gets the factor 1+beta; for each half period H the pair (h,beta) is solved from the neighbor. Solutions of the true equation are the zeros of beta(H). Every point is saved.
usage: betaH.py state tag H1,H2,..."""
from cont import *
if __name__=='__main__':
    a=sys.argv; f0=D0+'/st/'+a[1]; s0,h0,H0=load(f0); n=DDSol(s0.ne,s0.k,s0.eps,s0.N,s0.q,s0.sb,s0.br); n.mode=1; z=np.load(f0+'.npz'); past=[(H0,np.stack([h0,z['hl'] if 'hl' in z.files else 0*h0],-1),0.)]; log=D0+'/st/beta_%s.npz'%a[2]
    tab=[(H0,0.)]
    for H in [float(v) for v in a[3].split(',')]:
        if os.path.exists(log): 
            zz=np.load(log); 
            if len(tab)==1 and len(zz['tab'])>1: tab=[tuple(v) for v in zz['tab']]; past=[(p[0],zz['h%d'%i],p[1]) for i,p in enumerate(tab[-2:])]
        if any(abs(t[0]-H)<1e-9 for t in tab): continue
        w=lag([p[0] for p in past],np.array([H]))[0] if len(past)>1 and not (len(past)==2 and 'RAW' in os.environ and past[0][0]==H0) else [0.]*(len(past)-1)+[1.]; h=np.stack([sum(v*p[1][...,0] for v,p in zip(w,past)),0*past[0][1][...,1]],-1); b=float(sum(v*p[2] for v,p in zip(w,past))); hh,b,ok=bnewton(n,h,H,b,it=14,tol=1e-7)
        if not ok: print('H %.6f not solved'%H,flush=True); break
        b=b[0] if np.size(b)>1 else b; past=(past+[(H,hh,b)])[-2:]; tab.append((H,b)); np.savez(log[:-4]+'.tmp.npz',tab=np.array(tab),**{'h%d'%i:p[1] for i,p in enumerate(past)}); os.replace(log[:-4]+'.tmp.npz',log); print('H %.6f P %.6f beta %.6e min rho_c %.6f'%(H,2*H,b,rmin(n,hh[...,0],H)),flush=True)
