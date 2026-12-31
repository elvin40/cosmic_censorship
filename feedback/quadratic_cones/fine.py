"""Local search for one solution (argument 5), instant form, fine resolution in delta."""
import sys; from search import *
nm,kind=sys.argv[5],'amp'; G[nm]=(G[nm][0],)+C[nm]; b=Bg(nm); x0=[float(v) for v in sys.argv[1:5]]
def F(v):
    a0,a1,lg,be=v
    if not(0<=a0<=5 and -5<=a1<=3 and -3<=lg<=2.5 and -.9<=be<=6): return 9.
    r=best(b,kind,(a0,a1,np.exp(lg),be,0.),lo=-2.,hi=.4,it=6); open(D+'/logs/fine%s.txt'%nm,'a').write('%.4f  %.3f %.3f %.3f %.3f\n'%(r,a0,a1,lg,be)); return -r
minimize(F,x0,method='Nelder-Mead',options=dict(maxfev=40,initial_simplex=np.array([x0]+[np.array(x0)+d for d in np.diag([.6,-.6,.4,.7])])))
