"""Item 12: designed lines, 140 values of s from 0.05 to 3 s_R (s_R = first s at which not all rays arrive), code dn.py. For every ray that arrives at both s of a neighboring pair:
min of dlogK/dlogs (M3: >=0) and of the finite form of (E), dlogW/dlogs with W=1-exp(-K) (E: >=2). Floor K>1e-7. m3.csv: line,N,s_R,min slope K (s/s_R,v,K), min slope W (s/s_R,v,K).
Families: ker = metric bump at small radius y plus phi linear in r out to a (h=A(1-2r) or log), both signs, ratios; far = strong core plus weak far shell(s); dbl = lines at the double threshold ratio; rough = C^1 kinks and |r-c|^p, p=1.05; pow = |1-r^2|^p (below C^1), log = logarithmic profile."""
import os,sys,csv,numpy as np
from multiprocessing import get_context
sys.path.insert(0,'../scan')
import dn,ev
G=ev.G
L={}
for y,w in ((.05,.02),(.1,.04),(.2,.07)):
    for sg in (1,-1):
        for a in (.1,.4,1.5): L['ker_%g_%d_%g'%(y,sg,a)]=(3.,lambda r,y=y,w=w,sg=sg,a=a:a*G(r,y,w)/G(np.linspace(0,1,2001)[1:],y,w).max()+sg*(1-2*r)*np.exp(-(r/2.2)**8))
        L['kerlog_%g_%d'%(y,sg)]=(3.,lambda r,y=y,w=w,sg=sg:G(r,y,w)+sg*.3*np.log(r+.3*y)*np.exp(-(r/2.2)**8))
for c in (5.,9.):
    for w in (.1,.4):
        for a in (.02,.1,-.05): L['far_%g_%g_%g'%(c,w,a)]=(c+3*w,lambda r,c=c,w=w,a=a:.25*G(r,1.,.3)+a*G(r,c,w)/c)
for i,(ci,wi,co,wo,sg,q) in enumerate(((1,.3,3.,.5,1,.8109),(1,.3,3.,.5,-1,.8516),(1,.3,5.5,.2,-1,.9717),(1,.3,6.,2.,-1,.98106),(.45,.1,1.,.3,1,.9),(.45,.1,1.,.3,-1,.9))):
    for e in (-.02,-1e-3,1e-3,.02): L['dbl_%d_%g'%(i,e)]=(co+3*wo,(ci,wi,co,wo,sg,q*(1+e)))
for sd in range(8):
    a=np.random.default_rng(sd).normal(size=12);L['rough_%d'%sd]=(2.,lambda r,a=a:sum(x*np.abs(r-c)**1.05*(np.sign(r-c) if j%2 else 1) for j,(x,c) in enumerate(zip(a,np.linspace(.1,1.8,12)))))
for p in (.15,.4,.7): L['pow_%g'%p]=(1.6,lambda r,p=p:np.abs(1-r*r)**p)
for e in (1e-2,1e-3): L['log_%g'%e]=(1.6,lambda r,e=e:-.5*np.log((1-r*r)**2+e*e))
def thr(v,h):
    a=.005
    while dn.run(v,a*h)[0]==0:a*=1.1
    lo,hi=a/1.1,a
    while hi-lo>1e-8*hi:
        m=(lo+hi)/2
        if dn.run(v,m*h)[0]==0: lo=m
        else: hi=m
    return lo
def job(z):
    k,N=z;R,f=L[k];v=dn.grid(R,N,1.,.01,.4) if k[:3] in('pow','log') else np.linspace(0,R,N+1);r=v+1e-12
    if k[:3]=='dbl':
        ci,wi,co,wo,sg,q=f;a=G(r,ci,wi);b=G(r,co,wo);h=a*thr(v,a)+sg*q*b*thr(v,b)
    else: h=f(r)
    s0=thr(v,h);S=np.sort(np.r_[np.exp(np.linspace(np.log(.05),np.log(3),100)),1-10**np.linspace(-5,-1.3,20),1+10**np.linspace(-5,-1.3,20)]);K=[];n=[]
    for s in S: a=dn.run(v,s*s0*h);K.append(a[2]);n.append(a[1])
    K=np.array(K);o=[];j=np.arange(len(v)//40,len(v))
    for t in (0,1):
        Y=np.log(K if t==0 else -np.expm1(-K));d=np.diff(Y,axis=0)/np.diff(np.log(S))[:,None];d=np.where(np.isfinite(d)&(K[:-1]>1e-7),d,9e9)[:,j];i=np.unravel_index(np.argmin(d),d.shape);o+=['%.6f'%d[i],'%.5f'%S[i[0]],'%.4f'%v[j][i[1]],'%.3g'%K[i[0],j[i[1]]]]
        m=K[:-1][:,j]>.3;dd=np.where(m,d,9e9);i=np.unravel_index(np.argmin(dd),d.shape);o+=['K>.3: %.4f'%dd[i],'%.5f'%S[i[0]],'%.4f'%v[j][i[1]],'%.3g'%K[i[0],j[i[1]]]]
    return [k,N,'%.6f'%s0]+o
if __name__=='__main__':
    F='m3.csv';done={(l[0],int(l[1])) for l in csv.reader(open(F))} if os.path.exists(F) else set()
    with get_context('fork').Pool(6) as p,open(F,'a',newline='') as fh:
        for r in p.imap_unordered(job,[(k,N) for N in (800,1600) for k in L if (k,N) not in done]): csv.writer(fh).writerow(r);fh.flush();print(*r,flush=True)
