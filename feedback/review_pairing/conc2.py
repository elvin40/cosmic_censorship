"""Refinement of the largest dK (Hess K)^-1 dK (concavity of e^-K needs <=1). Data from hsearch.jsonl (conc rows); grid clustered at the critical ray c with core eps*; test space: 15 cosines and h; K at the last ray and at rays near c."""
from hsearch import *
sys.path.insert(0,FB+'review_scan');import dn
def conc(v,h,j,n=15):
    v=v[:j+1];h=h[:j+1];z=0j*v;V=v[-1];B=np.vstack([[np.cos(np.pi*i*v/V) for i in range(1,n)],h/np.abs(h).max()]);H=B@np.array([grad(v,h+1e-40j*b,z)[1].imag/1e-40 for b in B]).T;K,g,_=grad(v,h,0*v);y=B@g;H=(H+H.T)/2;D=1/np.sqrt(np.diag(H));H=H*D[:,None]*D;return float((y*D)@np.linalg.solve(H,y*D)),float(np.linalg.eigvalsh(H)[0]),float(K)
if __name__=='__main__':
    R=[r for r in map(json.loads,open('hsearch.jsonl')) if r['t']=='conc' and r['x']>=.99]
    for r in R:
        if len(sys.argv)>1 and r['b'] not in sys.argv[1:]: continue
        c=np.array(r['c']);F=lambda v:c@base(r['b'],v)
        for N in (300,600,1200):
            v=lin(1200);h=F(v);s=thr(v,h,1e-9);cr=v[min(allK(v,h*s*1.0005)[1],1200)];v=dn.grid(1.,N+1,cr,.002,.6);h=F(v);h=h*thr(v,h,1e-11)*r['x'];o=[]
            for j in sorted({N,min(N,int(np.searchsorted(v,cr))),min(N,int(np.searchsorted(v,cr))+N//40)}): o.append('V %.4f: %.4f (min eig %.2g, K %.3f)'%(v[j],*conc(v,h,j)))
            print(r['b'],r['x'],r['sd'],'N',N,'crit ray %.4f'%cr,' | '.join(o),flush=True)
