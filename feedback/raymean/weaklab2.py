"""Deeper search for the weak-field minimum of the strong form at interior labels: 16 logarithmic scales at the last ray down to 1e-4, and first cone nearly empty."""
import weaklab as W,numpy as np,zlib,json,sys
from weaklab import *
def B2(b,v): d=v[-1]-v;return np.array([np.exp(-((np.log(d+1e-4)+a)/.55)**2) for a in np.linspace(0,9,16)]).T
W.B=B2;W.grd=lambda N,b:(lambda x:np.r_[0,np.sort(1-x)[1:-1],1.])(geo(N,1e-4))
def t2(st):
    rng=np.random.default_rng(st);N=141;v=W.grd(N,'near');Bm=B2('near',v);f,c=adv.cma(lambda q:val(q,'near',N,Bm,v)[0],16,rng,260);return dict(st=st,f=float(f),c=list(map(float,c)),fine=[[float(t) for t in val(c,'near',M)] for M in (281,561,1121)])
if __name__=='__main__':
    import multiprocessing as mp
    with mp.get_context('fork').Pool(3) as p:
        for d in p.imap_unordered(t2,range(3)): open('weaklab2.jsonl','a').write(json.dumps(d)+'\n');print(d['st'],'%.4f'%d['f'],np.round(d['fine'],6).tolist(),flush=True)
