"""plateau statistics: extrema of a, times above thresholds per half period, decay of the defect, integral of (1-a) per half period"""
from full import *; import sys; from scipy.interpolate import make_interp_spline
pr=None
for f in sys.argv[1:]:
    s,h,H=load(f+'.npz'); q=s.cone(h,H); t=s.t(H); T=np.concatenate([t+j*H for j in (-1,0,1)]); a=make_interp_spline(T,np.tile(q['a'],3),k=9); x=np.linspace(0,H,20001); y=a(x); r=[2*H,q['P1a'],1-y.max(),y.min()]+[H*(y>c).mean() for c in (.8,.9,.95)]+[np.ptp(h[:,0]) if 0 else 2*abs(h[:,0]).max(),2*abs(q['F']*0+h@s.AC).max(),q['mu'][:,s.x<=1].max(),(q['a']/(1+q['a'])).max(),-np.log(1-y.max())/H]
    print(f,dict(zip('P P1a 1-amax amin T.8 T.9 T.95 swing0 swingC mumax muCmax -log(1-amax)/H'.split(),[float('%.8g'%v) for v in r])))
    if pr: print('    step in H %.5f, ratio of 1-amax %.3f = exp(-%.4f dH), steps T.8 T.9 T.95 swing0 swingC'%(r[0]/2-pr[0]/2,r[2]/pr[2],-np.log(r[2]/pr[2])/(r[0]/2-pr[0]/2)),np.round(np.array(r[4:9])-pr[4:9],4))
    pr=r
