"""Large rates at stored states: real roots of the determinant for 0<mu<1e5 (logarithmic scan), and winding number in larger boxes, on two grids. wide.py"""
from hom import *; import glob
def states():
    G=Grid(10,12); v=newton(G,flat_start(G),0.,1.); yield 'n=0 al=0 start',G,v,0.,1.
    v=newton(G,v,.03,1.); yield 'n=0 al=.03 start',G,v,.03,1.
    for f in sorted(glob.glob('pts/*.npz')): d=np.load(f); yield f,Grid(int(d['ne']),12),d['v'],float(f.split('_')[-1][:-4]),float(d['lam'])
for f,G0,v0,al,lam in states():
    for ne in (G0.ne,int(G0.ne*1.4)):
        G=Grid(ne,12); v=newton(G,regrid(G0,v0,G),al,lam); Ms=pmats(G,v,al,lam)
        from scipy.optimize import brentq
        mu=np.geomspace(.01,1e5,240); S=[edet(Ms,m) for m in mu]; r=[brentq(lambda m,c=max(S[i][1],S[i+1][1]):(lambda q:q[0].real*np.exp(q[1]-c))(edet(Ms,m)),mu[i],mu[i+1],xtol=1e-9) for i in range(len(mu)-1) if S[i][0]*S[i+1][0]<0]
        w=winding(Ms,(.05,60.,60.),260); print(f,'lam %.5f ne %d'%(lam,ne),'real rates in (0.01,1e5):',np.round(r,4),'winding box Re .05..60, |Im|<60: %.4f, largest phase step %.2f'%w,flush=True)
