"""Checks for M1_SCENARIOS.md. (1) crossing beams (2) identity e*Du (3) null-dust lens (4) cutoff rates (5) weights in F2."""
import numpy as np
rng=np.random.default_rng(0)
# (1) free massless beams from a core of radius O(R0): L x L crossings, every v in a dyadic block is met
def block(k,E0=.5,R0=1.):
    V=2.**k; E=E0*2.**-k; th=R0/V; L=int(np.ceil(4*V/E)); e=E/(2*L)   # 2L beams, energy e
    n1=np.array([np.sin(th/2),0,np.cos(th/2)]); n2=np.array([-np.sin(th/2),0,np.cos(th/2)])
    O=np.array([0,0,V]); m=2*e*np.sin(th/2)*1.0                       # rest mass^2 = 2 e^2 (1-cos th)
    m=np.sqrt(2*e*e*(1-np.cos(th))); g=2*e/m; s=m/.1                  # s: size with m/s=0.1
    # collision (i,j): t=V+a_i+b_j, x=O+a_i n1+b_j n2; duration g*s in t, hence ~2 g s in t+r; step a=g*s
    a=g*s; reach=L*a*L                                                # b step = L*a: times a*(i+Lj)
    core=[]; ub=[]
    for i,j in rng.integers(0,L,(4000,2)):
        ai,bj=a*i,a*L*j
        if bj>V: continue
        core+= [np.linalg.norm(O+bj*n2-(V+bj)*n1), np.linalg.norm(O+ai*n1-(V+ai)*n2)]
        x=O+ai*n1+bj*n2; ub.append(V+ai+bj-np.linalg.norm(x))
    return V,E,L,m/s,g,s,reach/V,max(core),max(np.abs(ub)),(s**2)*L*V/(L*a)
print('V E L m/s gamma s cover/V core max|u| sum s^2')
for k in (4,6,8,10):
    r=block(k); print(*['%.3g'%x for x in r]); assert r[6]>=1 and r[7]<3
# (2) sum over rays: int dv of (energy)*(du/dv) <= E*d is an identity; check Gauss-type lower bound: object rest mass m, factor g: sum e(1-cos)>=m/(2g)
for _ in range(2000):
    N=rng.integers(2,8); n=rng.normal(size=(N,3)); n/=np.linalg.norm(n,axis=1)[:,None]; e=rng.exponential(size=N)
    P=(e[:,None]*n).sum(0); Et=e.sum(); m=np.sqrt(max(Et**2-P@P,0)); 
    z=rng.normal(size=3); z/=np.linalg.norm(z); assert (e*(1-n@z)).sum()>=m*m/(2*Et)-1e-12
print('p_- >= m/(2 gamma): ok')
# (3) dust beam: a''=-V a on [0,d], V=8E/(W^2 d); parallel incoming ray, first zero <= d+W^2/(8E)
for E,W,d in ((.01,1,1),(.01,.3,1),(.1,.5,2),(1e-3,.05,1)):
    w=np.sqrt(8*E/(W*W*d)); l=np.pi/2/w if w*d>=np.pi/2 else d+1/(w*np.tan(w*d))
    print('E,W,d',E,W,d,'focal',round(l,3),'bound',round(d+W*W/(8*E),3),'max ratio lab',round(2*E/(3*d),4)); assert l<=d+W*W/(8*E)
# (4) linearised data on C_0: alpha=r^-q, (r^3 b)'=r^3*r*r^-(q+1)/r ... Lie component: (r^3 beta_A)'=r^3*|div a|*r = r^(3-q)
for q in (5,4):
    r=np.logspace(0,6,7); I=[(1-x**(4-q))/(q-4) if q!=4 else np.log(x) for x in r]; print('alpha rate',q,'r^4|beta| ->',np.round(I,2))
# (5) weights: pair P has weight r^W; norms on C: a3 b2 r1 bb0 ; on T: b3 r2 bb1 ab0
C=dict(a=3,b=2,r=1,bb=0); T=dict(b=3,r=2,bb=1,ab=0); G=dict(chih=2,eta=2,etab=2,chibh=1,omb=1,om=3,osc=2)
# (W, unknown, Gamma, Psi)
terms=[(6,'a','eta','b'),(6,'a','chih','r'),(6,'a','omb','a'),(6,'b','etab','a'),(6,'b','chih','b'),(6,'b','om','b'),(6,'b','osc','b'),
(4,'b','eta','r'),(4,'b','chih','bb'),(4,'b','chibh','b'),(4,'b','omb','b'),(4,'r','etab','b'),(4,'r','chibh','a'),(4,'r','osc','r'),
(2,'r','eta','bb'),(2,'r','chih','ab'),(2,'bb','etab','r'),(2,'bb','chibh','b'),(2,'bb','chih','bb'),(2,'bb','om','bb'),(2,'bb','osc','bb'),
(0,'bb','eta','ab'),(0,'bb','chibh','bb'),(0,'bb','omb','bb'),(0,'ab','etab','bb'),(0,'ab','chibh','r'),(0,'ab','om','ab'),(0,'ab','osc','ab')]
for W,x,g,y in terms:
    onC = W-C[x]-C[y]-G[g] if x in C and y in C else None
    onT = W-T[x]-T[y]-G[g] if x in T and y in T else None
    ok=(onC is not None and onC<=0) or (onT is not None and onT<=-2); print(W,x,g,y,'du-exponent',onC,'dv-exponent',onT,'ok' if ok else 'FAIL'); assert ok
# trchi bulk coefficient of the D-equation member: W+2-2p=0
assert all(W+2-2*p==0 for W,p in ((6,4),(4,3),(2,2),(0,1)))
