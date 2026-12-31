"""Newton homotopy F(u)=s F(u0), s: 1 -> 0, by pseudo-arclength continuation (passes folds). hom.py in(.npz of full.py) out ; or  hom.py third:NAME out nt ne k eps"""
import sys,os,time; from full import *; from blk import BLK
TOL=float(os.environ.get('TOL','1e-7'))
def fac(s,h,H):
    f,J=s.rhs(h,True); ht=s.Dt@h; ph=ht.ravel()/np.linalg.norm(ht); return np.r_[(ht/H-f).ravel(),0],BLK(s,H,J,-(ht/H**2).ravel(),ph)
def homotopy(s,h,H,ds=.05,nmax=200,verb=True,out=None):
    n=h.size; w=np.r_[np.full(n,1/np.sqrt(n)),1.]; ws=.3; dot=lambda a,b:((a[0]*w*w)@b[0])+ws**2*a[1]*b[1]
    u=np.r_[h.ravel(),H]; F0,B=fac(s,h,H); sg=1.; t0=B.solve(F0); T=(-t0,-1.); q=np.sqrt(dot(T,T)); T=(T[0]/q,T[1]/q); t1=time.time()
    for i in range(nmax):
        while True:
            v=u+ds*T[0]; g=sg+ds*T[1]; ok=False; last=np.inf; tr=[]
            for j in range(5):
                with np.errstate(all='ignore'): F,B=fac(s,v[:-1].reshape(h.shape),v[-1])
                if not np.isfinite(F).all(): break
                a=B.solve(-(F-g*F0),it=2); b=B.solve(F0,it=2); c=dot(T,(v-u,g-sg))-ds; e=(-c-dot(T,(a,0.)))/dot(T,(b,1.)); d=a+e*b; nd=np.sqrt(((w*d)**2).sum()); tr.append(nd); v=v+d; g+=e
                if nd<max(1e-2*ds,TOL): ok=True; break
                if nd>.6*last and nd<30*TOL: ok=True; break
                if nd>.6*last or nd>3*ds: break
                last=nd
            if ok: break
            ds/=2.5
            if verb: print('   reject',['%.0e'%x for x in tr],'lin %.0e'%B.err,flush=True)
            if ds<1e-5: print('ds small'); return u[:-1].reshape(h.shape),u[-1],False
        N=(b,1.); q=np.sqrt(dot(N,N)); sgn=np.sign(dot(N,T)); T=(sgn*b/q,sgn/q); u,sp,sg=v,sg,g
        if verb: print('%d s %.5f ds %.1e P %.7f it %d ds/dl %.2e  %.0fs'%(i,sg,ds,2*u[-1],j,T[1],time.time()-t1),flush=True)
        if out: save(out,s,u[:-1].reshape(h.shape),u[-1])
        if sg<=0 or sg<.02 and T[1]<0 and abs(sg/T[1])<.02: return s.newton(u[:-1].reshape(h.shape),u[-1])
        if j<=2: ds*=1.8
    return u[:-1].reshape(h.shape),u[-1],False
if __name__=='__main__':
    if sys.argv[1].startswith('third:'):
        from start import sample,T as TH; z=np.load(TH+'sol/%s.npz'%sys.argv[1][6:])['u']; nt,ne,k=map(int,sys.argv[3:6]); H=np.exp(z[-1]); s,h=sample(z[:-1],H,nt,ne,k,float(sys.argv[6]))
    else: s,h,H=load(sys.argv[1]+'.npz')
    h,H,ok=homotopy(s,h,H,out=sys.argv[2]); save(sys.argv[2],s,h,H); q=s.cone(h,H); print(sys.argv[2],ok,'P %.10f <a> %.10f P(1-a) %.10f flux %.1e tails %.1e %.1e amax %.8f mumax %.6f'%((2*H,q['am'],q['P1a'],q['flux'])+s.tails(h)+(q['a'].max(),q['mu'][:,s.x<=1].max())),flush=True)
