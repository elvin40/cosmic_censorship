from rcommon import *
def job(a):
    tag,T,M,N,gam=a; B,S=bgrun(tag,128,Tend=T+.4); K=spectral(B,S,T,M); D=ray_forms(K,B,N,gam); m=marg(*D['q']); sp=spec_margin(K,min(M//2,48),gam); s=sp[4]
    # compare on smooth data
    c=np.cos(5*D['X']); 
    Z=legendre(D['X'],9); X=D['x']; a1=D['P0']@Z; a2=K['o'].ev(s.P0@legendre(K['o'].x,9),X); err=abs(a1-a2).max()/abs(a2).max()
    # norm on data orthogonal to polynomials of degree<n (grid functions)
    M0=mass(D['X']); L=np.linalg.cholesky(M0).T; hf=[]
    for n in (8,16,32,64):
        F=L@np.polynomial.legendre.legvander(2*D['X']-1,n-1); q=np.linalg.qr(np.c_[F])[0]; YY=L@D['Y']; A=q.T@YY; Nn=np.linalg.svd(A)[2][np.linalg.matrix_rank(A,1e-6):].T; hf.append(np.linalg.norm(D['PY']@Nn,2))
    e=np.linalg.eigvalsh(D['q'][1]-m[1]*D['q'][0])/(m[1]*m[3])
    return '%s T %.3f M %d rays %d g %.2f: margin %+.4f at t %.0f, range %.0f..%.0f growth %.1f; spectral margin %+.4f; image diff smooth data %.1e; |P| %.1f; |P on data orth. to degree<8,16,32,64| %s; center ray %.3f; lowest eigenvalues %s'%(tag[4:],K['T'],M,N,gam,m[0],m[1],*m[2],np.sqrt(m[2][1]),sp[0],err,np.linalg.norm(D['PY'],2),np.round(hf,2),D['X'][D['lo']],np.round(e[:8],3))
if __name__=='__main__':
    J=[(TAGS[0],TX[0],64,N,1.5) for N in (100,200,400,800)]+[(TAGS[0],TX[0],96,400,1.5),(TAGS[1],TX[1],64,400,1.5),(TAGS[0],4.86,64,400,1.24),(TAGS[0],4.86,64,800,1.24)]
    from multiprocessing import Pool
    with Pool(4) as p:
        for r in p.imap(job,J): print(r,flush=True)
