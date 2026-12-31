import sys,json,numpy as np
sys.path.insert(0,'../refcode')
import ref
gam=0.373960716
def fam(name):
    g=lambda v,a,c,w:a*np.exp(-((v-c)/w)**2)
    # h = d(r phi)/dr on the first cone, r=v/2 there up to the label convention (label = initial radius)
    return {'one':lambda v:g(v,1,1.,.35)*v,                       # one pulse
            'two':lambda v:g(v,1,1.,.35)*v+g(v,.6,3.2,.35)*v}[name]
def grid(R,c,eps): return lambda N:ref.clus(R,N,c,eps)
def trapped(f,s,G,N,**q):
    v,vp=G(N);A,E,C,T,last,n=ref.go(v,vp,s*f(v),trap=True,**q);return T,C,v,last,n
