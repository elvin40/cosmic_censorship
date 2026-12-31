"""KN/137 on a decomposed domain with refinement at the equator ring. Free rates and fixed rates. Checkpoint after each stage."""
from dd import *; import time,json,os
sys.path.insert(0,'<repo>/feedback/vertex_search'); from kap import KPin,axis_kappa
VS='<repo>/feedback/vertex_search/'
P0=Basis(12,True); c0=np.load(VS+'cand137_12.npy')
def G0(x,z): return full(P0.jets(x,z)@c0)
class KP(KPin):
    def __init__(p,S,k,w=1.): p.k=k;p.w=w;z=np.linspace(1e-6,1-1e-9,801);S._ax={sg:[S.B.jets(0*z,sg*z)[:,0]] for sg in (1,-1)}
def zones(S,c,edges=((0,.5),(.5,.8),(.8,.9),(.9,.96),(.96,1.001))):
    U=S.Jf@c; R=np.sqrt((ricci_all(U)**2).sum(1)); I,_,V=IJ(U); r=np.hypot(S.xf,S.zf); mu=np.abs(S.zf/r); o=[]
    for a,b in edges:
        for nm,k in (('cap',mu>.4),('belt',mu<=.4)):
            m=(r>=a)&(r<b)&k
            if m.any(): o.append((a,nm,float('%.2g'%R[m].max()),float('%.3g'%np.sqrt(np.abs(I[m])/6).max())))
    return o
if __name__=='__main__':
    K=(1.4573,1.8202); G=[('A2',DD(8,[.6,.88,1.],[-1,-.4,-.12,.1,.4,1],4,4)),('B2',DD(8,[.6,.86,.95,1.],[-1,-.4,-.14,-.03,.1,.4,1],4,4)),('C2',DD(8,[.6,.86,.94,.98,1.],[-1,-.4,-.14,-.03,.1,.4,1],4,4))]
    prev=None
    for nm,B in G:
        f=f'c137_{nm}.npy'; S=DSolver(B); 
        for mode in ('fixed','free'):
            f=f'c137_{nm}_{mode}.npy'
            if os.path.exists(f): c=np.load(f)
            else:
                c=S.fitvals(prev(S.x,S.z) if prev else G0(S.x,S.z)) if mode=='fixed' else c
                t=time.time(); c,h=S.newton(c,it=25,stall=10,extra=KP(S,K) if mode=='fixed' else None); np.save(f,c); 
            if mode=='fixed': cf=c
            KP(S,K); q=axis_kappa(S,c); s=summary(S,c)
            print(nm,mode,'dof',B.N,'merit %.2e fine %.2e jump %.1e'%(S.merit(c),S.fine(c),S.jump(c)),'kappa',[round(float(k[0]),4) for k in q] if q else None,'psi %.4f D %.1e q %.3f'%(s['psi'],s['D'],s['q']),'%.0fs'%(time.time()-t if 't' in dir() else 0),flush=True); print('   ',zones(S,c),flush=True)
        prev=(lambda B,c:(lambda x,z:full(B.jets(x,z)@c)))(B,cf)
