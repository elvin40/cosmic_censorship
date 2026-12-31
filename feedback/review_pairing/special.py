"""Hess K at special data: exact echoing profiles (12 phases each, cone = last ray), slices late in critical runs, double thresholds (two shells both critical within 1e-3, both signs), at 0.99, 0.9999, 1-1e-6 of threshold. 16 splines and h; dust ratio at all radii. Rays V: last ray, and critical ray."""
from mid import *;from hsearch import small,dust
def data(q,v):
    k,p=q
    if k[:4]=='echo': z=Z2 if k=='echo2' else Z1;return CS(z['x'],z['h'][p])(v)
    if k=='late': return rnd(np.random.default_rng(900+p),v,'late')
    g=np.random.default_rng(p);A=np.exp(-((v-g.uniform(.08,.3))/g.uniform(.02,.06))**2);B=np.exp(-((v-g.uniform(.6,.85))/g.uniform(.04,.1))**2);j=int(.5*len(v));A=A*thr(v[:j],A[:j],1e-10);B=B*g.choice([-1,1]);lo,hi=0.,1.5*thr(v,B,1e-9)
    for _ in range(40):
        m=(lo+hi)/2
        if allK(v,.9999*A+m*B)[0]: hi=m
        else: lo=m
    return A+lo*(1+g.choice([-1e-3,1e-3,-1e-2]))*B
def job(a):
    q,x,N=a
    try:
        v=two(N,1.,.004,1.) if q[0][:4]=='echo' else lin(N);h=data(q,v);h=h*thr(v,h,1e-12)*x;c=allK(v,h/x*(1+1e-7))[1];o=[]
        for V in sorted({N,max(N//3,min(N,c))}): w=v[:V+1]/v[V];H=h[:V+1];o.append([round(float(v[V]),4)]+[float('%.5g'%t) for t in (*small(w,H,min(16,V//18)),dust(w,H)[0])])
        return a,o
    except Exception as e: return a,str(e)[:100]
if __name__=='__main__':
    F='special.jsonl';dn={json.dumps(json.loads(l)[0]) for l in open(F)} if os.path.exists(F) else set();Q=[((k,p),x,N) for N in (320,640) for k,P in (('echo2',range(0,192,16)),('echo1',range(0,128,11)),('dbl',range(12)),('late',range(12))) for p in P for x in (.99,.9999,1-1e-6)]
    with get_context('fork').Pool(4) as p,open(F,'a') as fh:
        for r in p.imap_unordered(job,[q for q in Q if json.dumps(q) not in dn]): fh.write(json.dumps(r)+'\n');fh.flush()
