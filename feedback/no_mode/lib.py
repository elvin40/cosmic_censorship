"""Shared loader: background, Magnus steps, operators. Reuses the head of review_return_map/sweep.py (background on the label frame) and return_map/family.py (K=1/3)."""
import sys,os; os.environ.setdefault('OMP_NUM_THREADS','2'); sys.dont_write_bytecode=True
import numpy as np
D=os.path.dirname(os.path.abspath(__file__)); F=D+'/..'
def load(nm,m,el=()):
    """dict: E[i] step maps (basic time H, m steps), hs (m+1,nx), Lrow: functions th,a,ze on C, qrow[i] (response), zrow[i] (delta zeta), sg"""
    if nm=='K13':
        sys.path[:0]=[F+'/return_map',F+'/ladder']; import family as fm; from scipy.linalg import expm
        J,k=el or (12,8); s=fm.E(np.r_[1.,.75,2.**-np.arange(1,J+1),0.],k); H=1.7227; h,aC=fm.state(1/3,s); r,L=s.rhs(h[None],True); L=L[0]; dt=H/m; e=expm(L*dt); kk=np.sqrt(1/3)
        ts=np.arange(m+1)*dt; hs=h[None]+kk*ts[:,None]; E=[e]*m; Ls=np.array([L]*(m+1)); sg=1.; rhs0=np.array([r[0]]*(m+1)); mean=s.A[-1]; c0=kk*H
    else:
        src=open(F+'/review_return_map/sweep.py').read(); i=src.index("w=np.linalg.eigvals"); g={'__file__':F+'/review_return_map/sweep.py','__name__':'x'}; old=sys.argv; sys.argv=['x',nm,str(m)]+[str(q) for q in el]
        exec(compile(src[:i],'sweep_head','exec'),g); sys.argv=old
        s,H,hs,E,ts,sg,c0=g['s'],g['H'],g['hs'],g['E'],g['ts'],g['sg'],g['c0']; rhs0,Ls=s.rhs(hs,True); mean=s.eC@s.A   # mean over [0,1], C may be inside the grid
    ep=1e-30; nx=s.nx; I=np.eye(nx); th,G,B=s.fields(hs); aC=G@s.eC-1; thC=th@s.eC
    qrow=np.array([(lambda g_:g_.imag/ep/g_.real)(s.fields(h[None]+1j*ep*I)[1]@s.eC) for h in hs])      # d log(1+a_C)
    ze=-rhs0@mean; zrow=-np.einsum('j,ijk->ik',mean,Ls)
    D_=np.einsum('ijk,ik->ij',Ls,hs)-rhs0
    return dict(s=s,H=H,E=E,ts=ts,hs=hs,sg=sg,c0=c0,a=aC,th=thC,ze=ze,q=qrow,z=zrow,D=D_,L=Ls,x=s.x,nx=nx,f=thC**2-ze**2,kap=np.trapezoid(aC,ts)/H,f0=rhs0)
