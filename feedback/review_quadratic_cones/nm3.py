"""Nelder-Mead over the weight for solution 3 with the second-order scheme; objective = largest delta. Writes logs/nm3.log. usage: nm3.py a0 a1 g be"""
import sys; x0=[float(v) for v in sys.argv[1:5]]; sys.argv=['x','3','130','240','-.3','.1']; exec(open('instant3.py').read().split('for W in Ws:')[0])
src=open('instant3.py').read().split('for W in Ws:')[1]
from scipy.optimize import minimize
def F(v):
    if not(0<=v[0]<=5 and -5<=v[1]<=3 and .05<v[2]<8 and 0<=v[3]<=8): return 9.
    ns=dict(globals()); ns['Ws']=[' '.join('%r'%float(z) for z in v)]; ns['lo0'],ns['hi0']=-.3,.1; ns['print']=lambda *a,**k:None; exec('for W in Ws:'+src,ns); d=(ns['lo']+ns['hi'])/2; print('%.4f'%d,np.round(v,4),flush=True); return -d
minimize(F,x0,method='Nelder-Mead',options=dict(maxfev=60,initial_simplex=np.array([x0]+[np.array(x0)+d for d in np.diag([.05,.12,.03,-.25])])))
