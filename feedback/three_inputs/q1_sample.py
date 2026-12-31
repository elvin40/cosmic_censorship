"""Q1: the variation quantities on the 22 stored systems of PERIODIC_INDEX and on 50 new random systems (law 6, lam4<-0.05, integrated to 1e-4). N4=384 for the stored files."""
import os,sys,glob; os.environ['N4']='384'; os.environ['RICH']='0'; sys.argv=sys.argv[:1]; from q1_opt import *; from scipy.linalg import eigh
def q3(P0,b):
    e=[]; dP,db=d(P0),d(b)
    for i in range(0,N,2): e.append([f(eigh(X,P0[i],eigvals_only=True)) for X in (dP[i],dP[i]+db[i]) for f in (lambda v:v[0],lambda v:v[-1])])
    e=np.array(e); return [H*abs(e[:,:2]).max(),H*np.maximum(e[:,1],0).mean(),H*abs(e[:,2:]).max(),H*np.maximum(e[:,3],0).mean()]
R=np.array([q3(z['P0'],z['b']) for z in (np.load(f) for f in sorted(glob.glob(D+'/../periodic_index/model4*_ex*.npz')))]); S=[]; rg=np.random.default_rng(7); tr=0
while len(S)<50:                                                                  # generator of model4b.py, keep the construction M4.build
    tr+=1; A=rg.uniform(.2,1.6); ze=A*np.cos(T)+rg.normal()*.2*A*np.cos(3*T)+rg.normal()*.2*A*np.sin(3*T); L=.25*rg.normal(size=4); cq=rg.uniform(.2,1.9)+L[0]*.3*np.cos(2*T)+L[1]*.3*np.sin(2*T); rr=np.exp(L[2]*np.cos(2*T)+L[3]*np.sin(2*T))
    if cq.min()<=0 or cq.max()>=2: continue
    wh=curve(ze,cq,rr); r=None if wh is None else M4.build(ze,wh,cq,.02,10**rg.uniform(-2.5,0))
    if r is None or not r['ok'] or r['lam4']>=-.05: continue
    w1,M1=rates(r,1.); e1=abs(M1@np.r_[-ze[0],r['hp'][0]]+np.r_[-ze[0],r['hp'][0]]).max()
    if e1<1e-4: S.append(q3(r['P0'],r['b']))
for nm,X in (('22 stored',R),('50 new (of %d tried)'%tr,np.array(S))): print(nm,'| min and median of cH(P0) %.2f %.2f; H<c+>(P0) %.2f %.2f; cH(P1) %.2f %.2f; H<c+>(P1) %.2f %.2f'%tuple(v for j in range(4) for v in (X[:,j].min(),np.median(X[:,j]))))
