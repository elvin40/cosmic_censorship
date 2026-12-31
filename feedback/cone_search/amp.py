"""Cone about the amplitude perturbation. Normalized: x0 = h - c h_u (c so that dphi(1)=0), l(f)=V_f(x1)/V_x0(x1), relative radius d: |f - l x0| <= d*max|x0|*om*l."""
from twosided import *
from multiprocessing import Pool
OM={'1':lambda x:x*0+1.,'p4s.7':lambda x:1/(1+(x/.7)**4),'p2s.7':lambda x:1/(1+(x/.7)**2),'p4s.5':lambda x:1/(1+(x/.5)**4),'p8s.8':lambda x:1/(1+(x/.8)**8)}
def setup(tag,T,M,Bn=128):
    B,S=bgrun(tag,Bn,Tend=7.0); K=kit(B,S,T,M); o=K['o']; Q,P=quot(K); return K,o,Q,P
def ell(K,o,x1,x0):                              # V at x1, interpolated
    GV=o.ev(np.eye(o.N),x1)[0]@(o.J@np.diag(o.x**2)@K['W']); return GV/(GV@x0)
def job(a):
    tag,T,M,xs,oms=a; K,o,Q,P=setup(tag,T,M); x0=Q@K['h']; x0/=abs(x0).max(); out=[]
    for x1 in xs:
        l=ell(K,o,x1,x0)
        for nm in oms:
            om=OM[nm](o.x); m=max((margin(P,l,x0,om,d)[0],d) for d in np.geomspace(.05,1.5,18)); out.append((round(float(m[0]),3),round(m[1],2),x1,nm,round(grow(P,l,om,m[1],x0),1),round(l@P@x0,1)))
    return tag,M,K['T'],sorted(out)[::-1][:3]
if __name__=='__main__':
    xs=(.3,.35,.4,.45,.5,.6,.8,1.); oms=list(OM); print('columns: margin, d, x1, weight, lower bound of growth factor on the cone, l(P x0)')
    J=[(TAGS[0],T,48,xs,oms) for T in np.arange(4.0,5.72,.12)]+[(TAGS[0],T,48,xs,oms) for T in np.arange(4.62,5.06,.04)]+[(TAGS[1],T,48,xs,oms) for T in np.arange(4.0,4.7,.06)]+[(t,T,M,(.4,.45),oms) for t,T in ((TAGS[0],4.84),(TAGS[0],4.9),(TAGS[1],4.36),(TAGS[1],4.42)) for M in (32,64,96)]
    with Pool(12) as p:
        for r in p.imap(job,J): print(r[0][4:],r[1],'%.3f'%r[2],r[3],flush=True)
