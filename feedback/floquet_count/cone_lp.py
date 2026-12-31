"""Worst case over ALL polynomial data of degree<=n in an explicit convex cone: is the image after k half echoes in the cone? q=V/r^3.
Cones: a: q>=0; b: q>=0, q nonincreasing; c: q>=0, V nondecreasing. Output: min over the cone of min_r (image q)/mean(image abs scale), LP."""
from common import *
from scipy.optimize import linprog
from multiprocessing import Pool
def job(a):
    tag,T=a; B,S=bgrun(tag,128,Tend=6.5); P,C,h,R,u,t=hmap(B,S,T,64); o=C.o; out=[]
    y=np.linspace(.03,1,60); E=np.cos(np.outer(np.arccos(2*y-1),np.arange(64)))@o.C; Dy=E@o.D
    L=Vof(o,h,R,np.eye(64)); q=(E@L)/y[:,None]**3; Vy=Dy@L; qy=Vy/y[:,None]**3-3*q/y[:,None]
    cones={'a':[q],'b':[q,-qy],'c':[q,Vy]}; line='%s T %.2f'%(tag,t)
    for nm,c in cones.items():
        for deg in (8,14):
            Bm=np.polynomial.chebyshev.chebvander(2*o.x-1,deg); G=np.vstack([z@Bm for z in c]); s=(np.trapezoid(q,y,axis=0)@Bm)
            for k in (1,2):
                Im=np.vstack([z@np.linalg.matrix_power(P,k)@Bm for z in c]); worst=np.inf; ref=(np.linalg.matrix_power(P,k)*1.); w=[]
                nrm=np.trapezoid(q,y,axis=0)@ref@Bm
                sc=np.linalg.norm(G,axis=0); 
                for i in range(0,len(Im),3):
                    r=linprog(Im[i]/sc,A_ub=-G/sc,b_ub=np.zeros(len(G)),A_eq=(s/sc)[None],b_eq=[1.],bounds=(None,None),method='highs'); w.append(r.fun if r.status==0 else -np.inf if r.status==3 else np.nan)
                out.append('%s deg %d k %d: %.2g'%(nm,deg,k,np.nanmin(w)/99.8**k))
    return line+' | '+' | '.join(out)
if __name__=='__main__':
    with Pool(6) as p:
        for l in p.imap(job,[(TAGS[0],T) for T in np.arange(4.05,5.75,.2)]+[(TAGS[1],4.4),(TAGS[1],5.2)]): print(l,flush=True)
