import json,numpy as np
def full(f,alt):
    """state in the full-period representation (all harmonics)"""
    u=np.array([z for z in json.load(open(f)) if 'u' in z][-1]['u'])
    if not alt: return u
    k=(len(u)-2)//2; K=2*k; w=np.zeros(2*K+2); w[0:K:2]=u[:k]; w[K:2*K:2]=u[k:2*k]; w[-1]=u[-1]+np.log(2); return w
