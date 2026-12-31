"""winding of the echo phase of examples/data/thrmap5.jsonl on closed rectangular loops of the n=8 direction grid"""
import json,numpy as np; P0=3.445452402
R={tuple(np.round(json.loads(l)['c'],6)):json.loads(l) for l in open('../../examples/data/thrmap5.jsonl')}
def pt(i,j,n=8):
    x,y=np.array([i,j])/n*np.sqrt(2)
    if x*x+y*y>2.05: return None
    r2=min(x*x+y*y,2.); z=1-r2/2; w=np.array([z,x*np.sqrt(1-r2/4),y*np.sqrt(1-r2/4)]); return R.get(tuple(np.round(w/np.linalg.norm(w),6)))
w=lambda d:(d+P0/2)%P0-P0/2; out={}
for i0 in range(-6,1):
    for i1 in range(i0+2,6):
        for j0 in range(-6,2):
            for j1 in range(j0+2,8):
                L=[(i,j0) for i in range(i0,i1)]+[(i1,j) for j in range(j0,j1)]+[(i,j1) for i in range(i1,i0,-1)]+[(i0,j) for j in range(j1,j0,-1)]; q=[pt(*a) for a in L]
                if any(x is None or x.get('q') is None for x in q): continue
                p=np.array([x['q'] for x in q]); u=np.array([x['us'] for x in q]); d=w(np.roll(p,-1)-p); m=abs(d).max()/P0; out[(i0,i1,j0,j1)]=(m,round(d.sum()/P0),abs(np.roll(u,-1)-u).max())
for k,v in sorted(out.items(),key=lambda x:x[1][0])[:400:8]: print(k,'max phase step/P0 %.2f winding %d max step u* %.2f'%v)
import collections; print(collections.Counter(v[1] for v in out.values() if v[0]<.2),collections.Counter(v[1] for v in out.values() if v[0]<.3))
print([ (k,v) for k,v in out.items() if v[1]!=0 and v[0]<.35][:12])
print('--- loops with nonzero winding, smallest phase step'); 
for k,v in sorted([x for x in out.items() if x[1][1]!=0],key=lambda x:x[1][0])[:6]: print(k,'max phase step/P0 %.3f winding %d max step u* %.2f'%v)
print('LOOPS<.2:',[(k,v[1]) for k,v in out.items() if v[1]!=0 and v[0]<.2])
