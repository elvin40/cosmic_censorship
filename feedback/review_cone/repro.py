from rcommon import *
def job(a):
    tag,Nb,T,M,ns,gam=a; B,S=bgrun(tag,Nb,Tend=T+.4); K=spectral(B,S,T,M); out=[]
    for n in ns: m=spec_margin(K,n,gam); out.append('n%d %+.4f t %.0f..%.0f'%(n,m[0],*m[2])); q=m[7]
    s,l,lp=m[4:7]; e=np.linalg.eigvalsh(q[0]); w=np.linalg.eigvals(s.P0); w=w[np.argsort(-abs(w))][:5]
    return '%s bg %d T %.3f M %d g %.2f | '%(tag[4:],Nb,K['T'],M,gam)+' | '.join(out)+' | inertia+ %d |P| %.1f l(Px0) %.1f growth %.1f mult %s'%((e>0).sum(),np.linalg.norm(s.PZ,2),(s.ell(.45)@s.P0@s.Q@K['h'])/(s.ell(.45)@s.Q@K['h']),np.sqrt(m[2][1]),np.round(w,2))
if __name__=='__main__':
    o=Ops(48); B=BG(TAGS[0],128); h=np.cos(3*o.x)*.4; k,a,L=lin(o,h,np.eye(48),(1,1,1))   # linearization of the exact right side at fixed R motion, complex step
    R=lambda q:(lambda b,g,gb:.5*((gb-o.x*o.geo(h)[2][-1])*(o.D@q)+o.x*(o.B@g)*b))(*o.geo(q)); L2=np.array([R(h+1e-30j*e).imag/1e-30 for e in np.eye(48)]).T; print('linearization against complex step, max rel error %.1e'%(abs(L-L2).max()/abs(L).max()))
    A,Bf=TAGS; J=[(A,128,TX[0],M,ns,1.5) for M,ns in ((64,(8,16,24,32)),(96,(8,16,24,32,48)),(128,(16,32,48,64)),(160,(16,32,48,64,80,100)))]
    J+=[(A,96,TX[0],96,(16,32,48),1.5)]+[(Bf,128,TX[1],M,(16,32,48),1.5) for M in (64,96,128)]+[(A,128,4.86,128,(16,32,48,64),1.24),(Bf,128,4.36,128,(16,32,48,64),1.16),(A,128,TX[0]+HE,96,(16,32,48),1.8)]
    J+=[(A,128,TX[0]+d,64,(16,32),1.5) for d in (-.2,-.1,-.05,-.02,.02,.05,.1,.2)]
    from multiprocessing import Pool
    with Pool(4) as p:
        for r in p.imap(job,J): print(r,flush=True)
