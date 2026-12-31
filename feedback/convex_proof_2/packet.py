"""Direct test of D^2K(1;h)[d,d] for wave packets d near the center, background h=s v^2. Two codes: jet.run (exact derivative of the scheme of dn.py) and redshift/red.py (independent evolution, second difference)."""
import sys;sys.path[:0]=['../convex_proof','../pairing','../review_scan','../scan']
from jet import *
def G(R,N,w,frac=.5):  # half of the points in [0,2w], uniform pieces joined smoothly through a map
    x=np.linspace(0,1,N);a=2*w;return dn.grid(R,N,w,2*w,frac)
if __name__=='__main__':
    for x in (.9,.99):
        for w,cy in ((.02,4),(.02,8),(.02,16),(.05,8),(.1,8)):
            o=[]
            for N in (601,1201,2401):
                v=G(1.,N,w);h=v**2;h=h*EL.thr(v,h,1e-11)*x;d=np.exp(-((v-w)/(.35*w))**2)*np.cos(2*np.pi*cy*(v-w)/w);C=run(v,h,d);W=run(v,0*h,d);o.append((C[0,-1],2*C[2,-1],2*W[2,-1]))
            print('s/s* %.2f w %.2f cycles/w %d'%(x,w,cy),' | '.join('K %.4f D2K %.4e D2K2 %.4e ratio %.2f'%(a,b,c,b/c) for a,b,c in o),flush=True)
