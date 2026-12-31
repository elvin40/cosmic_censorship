from core import *
S=Solver(Sph(4)); f=lambda th,Y:np.stack([diagcone([2/3]*3,[1.6]*3)(th,Y)[:,k,l] for k,l in PAIR]+[0*Y[:,0]],1)
u=S.fit(f); U=S.U(u); U[:,160]=3**-.5; print('stiff FRW: max residual',np.abs(val(U,0)).max(),'without scalar',np.abs(val(S.U(u),0)).max())
