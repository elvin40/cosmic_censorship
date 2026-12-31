"""(a) phase count at rate 0 with the measured core; (b) sign changes of delta mu between the core and C for each computed mode, and of mu-1/2 for the background"""
import glob; from geom import *
def N(Z,nu): return (np.sqrt(Z*Z-nu*nu)-nu*np.arccos(nu/Z))/np.pi+.25
Zp={2:7.008,3:10.957,4:14.862,5:17.694}; Zf={2:9.12,3:12.89,4:16.76,5:19.44}; P=None
for n in (2,3,4,5):
    H=D[n][0]; a=[N(Z[n],-H/L0) for Z in (Zp,Zf)]; print(n,'number of zeros with rate>0: core %.2f, fitted Z %.2f'%tuple(a),'step', None if P is None else np.round(np.subtract(a,P),2)); P=a
def dmu(s,h,v):
    e=1e-5*abs(h).max()/abs(v).max(); f=lambda y:(lambda q:1-q[2]/q[1])(s.fields(y)); return (f(h+e*v)-f(h-e*v))/2/e
for f in ('s2a','s3a','s4r','s5t'):
    s,h,H=load('../ladder/'+f+'.npz'); q=s.cone(h,H); t=s.t(H); Z=np.linalg.solve(s.De.toarray()/H-np.eye(s.nt),-2*q['B'][:,0]); xc=np.exp(.12)*Z/2; pl=np.where((q['a']>.9))[0]; mu=q['mu']
    def cnt(y):
        o=[]
        for i in pl: g=np.geomspace(xc[i],1,400); r=s.ev(g)@y[i]; o.append(int((r[1:]*r[:-1]<0).sum()))
        return dict(zip(*[a.tolist() for a in np.unique(o,return_counts=True)]))
    print(f,'background mu-1/2',cnt(mu-.5))
    for m in sorted(glob.glob('../ladder/mode_%s_*.npy'%f),reverse=True): print('   rate',m[-10:-4],'sign changes: number of slices',cnt(dmu(s,h,np.load(m).astype(float))))
