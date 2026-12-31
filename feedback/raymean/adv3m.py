import numpy as np
def m2(R):
    K,k,T=R;return np.where(K>0,(k/2-np.expm1(K)-T)/np.where(K>0,K*np.expm1(K),1),9.)
