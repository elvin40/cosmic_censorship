"""Fourth-order parts as exact quartic forms (piecewise constant g): Ra4 (radii), Rb4 (field), X4-S (entropy part), gap4=K4-S. Minima relative to K2^2, on [1,X)."""
import sys;sys.path[:0]=['../w4_proof','../order2']
import numpy as np
from gform import nodes,mats,tensor;from dens import forms;from parts import minim,val,sym;from quartic import E2
def all4(e,chunk=2500):
    n=len(e)-1;a,b,w=nodes(e,True);X=np.zeros((n*n,n*n));R=np.zeros((n*n,n*n));Mc=np.zeros((n*n,n*n))
    for c in range(0,len(a),chunk):
        A,B,W=a[c:c+chunk],b[c:c+chunk],w[c:c+chunk];F=forms(A,B,e);d=B-A;f=lambda q:q.reshape(len(A),-1)
        l=np.clip(e[1:][None],A[:,None],B[:,None])-np.clip(e[:-1][None],A[:,None],B[:,None]);mid=(np.clip(e[1:][None],A[:,None],B[:,None])+np.clip(e[:-1][None],A[:,None],B[:,None]))/2
        Bv=l*(B[:,None]-mid);g=((B[:,None]>e[:-1][None])&(B[:,None]<=e[1:][None])).astype(float);be=g-l/d[:,None];bB=(be[:,:,None]*Bv[:,None,:]+Bv[:,:,None]*be[:,None,:])/2
        LL=F['Eb']+F['G'];X+=(f(LL)*(W*A*B/d)[:,None]).T@f(F['p'])                          # X4 = int int (E-P) beta^2 ab/d
        Mc+=(f(LL+F['P'])*(W*A*A/d)[:,None]).T@f(F['p'])                                # Mc = int int E beta^2 a^2/d (scaled field changes nu)
        c3=lambda q:q[:,None,None]
        Q=2*c3(B)*(c3(B*d)*F['p']+c3(A*d)*F['bU']+bB);R+=(f(F['P'])*(W/d**2)[:,None]).T@f(Q)   # Rb4
    I,k=tensor(e);S=.5*E2(e);return I,k,X,R,I-X-R,S,Mc
if __name__=='__main__':
    for n in (20,):
        e=np.geomspace(1,300,n+1);I,k,X,R,Q,S,Mc=all4(e);g=1/(2*e[:-1]*e[1:]);print('h=v check n=%d'%n,'K4*4320/13 %.4f'%(val(I,g)*4320/13),'Ra4*3456 %.4f'%(val(Q,g)*3456),'X4 %.6f Rb4 %.6f'%(val(X,g),val(R,g)))
    for n,Xm in ((14,10),(20,30),(26,100)):
        e=np.geomspace(1,Xm,n+1);I,k,X,R,Q,S,Mc=all4(e);M={'gap4':I-S,'Ra4':Q,'Rb4':R,'Ra4+Rb4':Q+R,'X4-S':X-S,'eta=Mc+Ra+Rb':Mc+Q+R,'entropy':X-S-Mc}
        for t in ('Ra4','Rb4','eta=Mc+Ra+Rb','entropy'):
            c,g=minim(M[t],k,4);K=k@g**2;print('[1,%d) n=%d minimize %-12s'%(Xm,n,t),{q:round(val(m,g)/K**2,4) for q,m in M.items()},flush=True)
            np.savez('m4_%d_%s.npz'%(n,t.split('=')[0]),e=e,g=g/np.sqrt(K))
