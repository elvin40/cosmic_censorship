"""Maximize the slope |grad ln s*| on the unit sphere of coefficients (infinite at a fold; margin=1/sqrt(1+slope^2)).
Families: 'g8' = author's 8 Gaussian pulses c=1..4.5, w=.35, each scaled to its own threshold (SCAN.md 2.4.2); 'g8n' = same centers, w=.15; 'in7' = centers .25 to 4, widths c/3; 'fam3' = three-parameter family with the second echoing solution, raw amplitudes.
Search at N=400, then the best data at 800, 1600, 3200. On the best data the plane (a, grad direction) is scanned for jumps as in fold.py (angles within +-0.15).
Usage: climb.py seeds gens nproc -> climb.csv (skip-if-done), climbbest/"""
import os,sys,csv,time,numpy as np
from multiprocessing import get_context
import fold,kap
def basis(b,N):
    if b=='fam3': R=8.;f=[fold.fam3(np.eye(3)[i]) for i in range(3)]
    if b=='g8': R=6.3;f=[fold.pulse(c,.35) for c in np.arange(1,4.6,.5)]
    if b=='g8n': R=5.;f=[fold.pulse(c,.15) for c in np.arange(1,4.6,.5)]
    if b=='in7': R=5.5;f=[fold.pulse(c,c/3) for c in (.25,.4,.63,1.,1.6,2.5,4.)]
    P=fold.Plane(R,f[0],f[0],N);P.M=np.array([g(P.v) if b=='fam3' else P.nrm(g(P.v)) for g in f]);return P
def S(P,a,g,tol=1e-9): P.b1=a@P.M;return P.thr(0.,g,tol)[0]
def slope(P,a,e=1e-3):
    a=a/np.linalg.norm(a);s=P.first(a@P.M,f=1.15);s=S(P,a,s);g=np.array([np.log(S(P,a+e*u,s)/S(P,a-e*u,s))/(2*e) for u in np.eye(len(a))]);return g-a*(g@a),s
def job(z):
    b,sd,gens=z;t=time.time();P=basis(b,400);n=len(P.M)
    y,x=kap.cma(lambda a:-np.linalg.norm(slope(P,a)[0]),n,sd,gens);x/=np.linalg.norm(x);np.save(f'climbbest/{b}_{sd}.npy',x);out=[b,sd,gens,'slope400 %.4f margin %.4f'%(-y,1/np.hypot(1,y))]
    for N in (800,1600,3200)[:3 if n==3 else 2]: Q=basis(b,N);g,s=slope(Q,x);out.append('%d: %.4f s %.6f'%(N,np.linalg.norm(g),s))
    g,s=slope(P,x);P.b1=x@P.M;P.b2=(g/np.linalg.norm(g))@P.M;T,two,j=fold.curve(P,np.linspace(-.15,.15,61),1e-3);C=fold.corners(P,T);K=sorted(T);sl=np.diff(np.log([T[a][0] for a in K]))/np.diff(K);i=np.argmax(abs(sl))
    return out+['plane: pts %d two %d jumps %d corners %d max|jump| %.1e maxslope %.4f at %.4f'%(len(T),len(two),len(j),len(C),max([abs(c['jump']) for c in C]+[0]),sl[i],K[i]),'%.0fs'%(time.time()-t)]
def safe(z):
    try: return job(z)
    except Exception as e: import traceback; return [z[0],z[1],z[2],'ERROR '+traceback.format_exc()[-400:]]
if __name__=='__main__':
    os.makedirs('climbbest',exist_ok=True);F='climb.csv';done={tuple(l[:2]) for l in csv.reader(open(F))} if os.path.exists(F) else set()
    J=[(b,sd,int(sys.argv[2])) for sd in range(int(sys.argv[1])) for b in ('g8','g8n','in7','fam3')];J=[z for z in J if (z[0],str(z[1])) not in done]
    with get_context('fork').Pool(int(sys.argv[3])) as p,open(F,'a',newline='') as fh:
        for o in p.imap_unordered(safe,J): csv.writer(fh).writerow(o);fh.flush();print(o,flush=True)
