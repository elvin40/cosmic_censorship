"""Summary of adv.jsonl: recompute minimum on the fine grids with a correct mask (.01<K<3)."""
from adv import *
from concurrent.futures import ThreadPoolExecutor
R=[]
for l in open('adv.jsonl'):
    o=json.loads(l);kd,F,tg,sd=o['key'];S={'center':1e-5,'ray':1e-4,'unif':1}[kd];p=np.array(o['p']);z=[]
    for N in (321,641):
        P=Prob(kd,F,N,sd,S);K,e,x=P.ev(p);m=(K>.01)&(K<3);z+=[float(np.where(m,(e-1)/K,9e9).min()),float(np.where(m,e,9e9).min()),float(np.where(m&(K>.3),e,9e9).min())]
        i=np.where(m,(e-1)/K,9e9).argmin()
    R.append(z);print(o['key'],'min (q-1)/K: %.4f %.4f'%(z[0],z[3]),'min q (K>.01): %.4f %.4f'%(z[1],z[4]),'min q (K>.3): %.4g %.4g'%(z[2],z[5]),'label %.3g %.3g K %.3f x %.4f'%(P.v[P.li[i]],P.v[P.lj[i]],K[i],x),flush=True)
