"""Extend the sequence of smooth self-similar interiors to large n. Uses counting/smooth_seq.py (orbit, curve) with series order and precision scaled to n.
Usage (from counting/): ladder.py n1 n2 ...   Appends to ../ladder.json after each n (skip if done)."""
import sys,json,os,time
sys.path.insert(0,'.')
import mpmath as mp
from multiprocessing import Pool
import smooth_seq as S
OUT='../ladder.json'
def Cc(K,n,L):
    K=mp.mpf(K);kap=K/(1-K);w,p=S.orbit(K,[mp.mpf(L)],M=40+n)[0];A=S.curve(K,n+40);return (w-mp.polyval(A[::-1],p))/p**kap
def zero(n,L=5):
    mp.mp.dps=80+int(4.5*n);t=time.time()
    f=lambda ka:Cc(ka/(1+ka),n,L);a,b=mp.mpf(n)+mp.mpf('.02'),mp.mpf(n)+mp.mpf('.6');fa,fb=f(a),f(b)
    if fa*fb>0: return n,None,time.time()-t
    for _ in range(40):
        m=(a+b)/2;fm=f(m)
        if fm*fa>0:a,fa=m,fm
        else:b,fb=m,fm
    return n,mp.nstr((a+b)/2,14),time.time()-t
if __name__=='__main__':
    d=json.load(open(OUT)) if os.path.exists(OUT) else {}
    ns=[int(a) for a in sys.argv[1:] if a not in d]
    with Pool(9) as P:
        for n,k,t in P.imap_unordered(zero,ns,1):
            d[str(n)]=k;json.dump(d,open(OUT,'w'));print(n,k,'offset',None if k is None else float(mp.mpf(k)-n),'%.0fs'%t,flush=True)
