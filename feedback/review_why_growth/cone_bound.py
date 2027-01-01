"""Check of the bound theta_C(t)^2 <= (1+a(t)) int_t^oo exp(-(gamma(s)-gamma(t))) ds (Lemma A of the review) on stored echoing solutions and K=1/3."""
import numpy as np, os, sys
D=os.path.dirname(os.path.abspath(__file__))+'/../domination/data/'
print('K=1/3: theta^2 = 3, bound = (4/3)*3 = 4')
for nm in sys.argv[1:]:
    z=np.load(D+nm+'.npz'); h,A,x,t=(z[k] for k in ('hs','A','x','ts')); xi=np.r_[0,1/x[1:]]
    th=h-h@A.T; G=np.exp(((th*th*xi)@A.T)*x); a=(G/(G@A.T)-1)[:,-1]; g=np.r_[0,np.cumsum((a[1:]+a[:-1])/2*np.diff(t))]
    I=np.r_[0,np.cumsum((np.exp(-g)[1:]+np.exp(-g)[:-1])/2*np.diff(t))]; tail=I[-1]/(1-np.exp(-g[-1])); B=(1+a)*np.exp(g)*(tail-I); q=th[:,-1]**2/B
    print('%-9s max theta^2 %.3f  max theta^2/bound %.3f'%(nm,(th[:,-1]**2).max(),q.max())); assert q.max()<=1
