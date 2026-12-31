"""Count outside |z|=exp(1.05 chi H) on the small-<a> interiors, domain X = min(50, 7/<a>), values eps=0,1 only."""
from cases import *; from major import majorant; from multiprocessing import Pool
A={'rough 2':.078,'rough 3':.073,'rough 4':.152,'rough 6':.127,'rough 9':.153,'rough 14':.072,'rough 15':.073,'rough 16':.167,'rough 18':.126,'rough 25':.052,'rough 26':.049,'rough 27':.072,'rough 30':.126,'rough 33':.16,'long 3 1 0':.132,'long 4 1 0':.085,'long 6 1 0':.042,'long 6 1.4 0':.082,'path 0.2':.052,'path 0.3':.112}
def job(q):
    nm,X=q; b=make(nm,X,.07); a=b.amean(); chi=majorant(b,False,0.); R=np.exp(1.05*chi*b.H); Z=[np.linalg.eigvals(p) for p in b.map(.8*a/(1-a),(0.,1.),cfl=1.)]; z=Z[1][np.argsort(-abs(Z[1]))][:4]
    return '%-12s X=%.0f <a>=%.4f chi=%.4f outside: eps0 %d eps1 %d | rates '%(nm,X,a,chi,(abs(Z[0])>R).sum(),(abs(Z[1])>R).sum())+' '.join('%.4f(angle %.2f)'%(np.log(abs(w))/b.H,abs(np.angle(w))/np.pi) for w in z)+' | second/<a> %.2f'%(np.log(abs(z[1]))/b.H/a)
if __name__=='__main__':
    with Pool(6) as p:
        for r in p.imap_unordered(job,[(n,min(50.,round(7/a))) for n,a in A.items()],1): print(r,flush=True)
