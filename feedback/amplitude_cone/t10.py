"""Sign of <h,S> modulo translation: a1*N(h^)=<h,S>-<h,v><v,S>/N(v). Parts on n=0..4 and on the threshold; four weights. Local density of <h,S>_w. Then a certified value for k^2=1/3 from closed formulas."""
from ac import *; from t5 import bode,ZK
WW={'x(1-x)':YQ*(1-YQ),'x^2(1-x)':YQ**2*(1-YQ),'(1-x)':(1-YQ),'author':W}
def parts(o,h):
    T,M,S,f=ops(o,h); v=hu_(o,h); r=[]
    for nm,w in WW.items():
        N=gram(o,w); hh=h@N@h; a=h@N@S; b=(h@N@v)*(v@N@S)/(v@N@v); c2=(h@N@v)**2/(v@N@v)/hh; r.append('%s: direct %+.3f, translation part %+.3f, sum %+.3f, cos^2(h,v) %.2f'%(nm,a/hh,b/hh,(a-b)/hh,c2))
    e=o.ev(np.eye(o.N),YQ)@o.D; dens=(e@h)*(e@S); return r,dens.min()/abs(dens).max(),YQ[dens<0].min() if (dens<0).any() else None
if __name__=='__main__':
    for n in range(5): o=Ops(64); h,_=bode(ZK[n],o); r=parts(o,h); print('n',n,r,flush=True)
    B,St=bgrun(TAGS[0],128,Tend=7.8)
    for T in 4.0+np.arange(12)*HE/12:
        for M in (64,96): o=Ops(M); r=parts(o,state(B,St,T,M)[1]); print('T %.2f M %d'%(T,M),r[0][0],r[0][3],r[1:],flush=True)
