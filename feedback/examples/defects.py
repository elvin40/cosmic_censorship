"""Winding of the echo phase on small cells of the hemisphere of directions (grid of thrmap.py). Prints the phase map and cells with nonzero winding."""
import json,sys,numpy as np; P0=3.445452402; n=int(sys.argv[1]); R={tuple(np.round(json.loads(l)['c'],6)):json.loads(l) for l in open('data/thrmap5.jsonl')}
def pt(i,j):
    x,y=np.array([i,j])/n*np.sqrt(2)
    if x*x+y*y>2.05: return None
    r2=min(x*x+y*y,2.); z=1-r2/2; w=np.array([z,x*np.sqrt(1-r2/4),y*np.sqrt(1-r2/4)]); return R.get(tuple(np.round(w/np.linalg.norm(w),6)))
G={(i,j):pt(i,j) for i in range(-n,n+1) for j in range(-n,n+1)}
print('phase*100/P0 (rows i)'); 
for i in range(-n,n+1): print(' '.join('%3d'%(100*G[i,j]['q']/P0) if G[i,j] and G[i,j].get('q') is not None else (' ..' if G[i,j] else '   ') for j in range(-n,n+1)))
print('A*100'); 
for i in range(-n,n+1): print(' '.join('%3d'%(100*G[i,j]['A']) if G[i,j] and 'A' in G[i,j] else '   ' for j in range(-n,n+1)))
w=lambda d:(d+P0/2)%P0-P0/2
for i in range(-n,n):
    for j in range(-n,n):
        c=[G[i,j],G[i+1,j],G[i+1,j+1],G[i,j+1]]
        if all(x and x.get('q') is not None for x in c):
            q=[x['q'] for x in c]; d=[w(q[(k+1)%4]-q[k]) for k in range(4)]; W=round(sum(d)/P0)
            if W: print('winding',W,'cell',i,j,'c',c[0]['c'],'max jump/P0 %.2f'%(max(map(abs,d))/P0),'phases',np.round(np.array(q)/P0,2),'A',[round(x['A'],3) for x in c],'us',[round(x['us'],2) for x in c])
