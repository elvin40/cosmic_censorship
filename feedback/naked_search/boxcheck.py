"""The undecided cells of the last level of box.py (cascade, rule max): repeated with a second grid cluster at the inner pulse and with 1601, 3201, 6401 rays."""
import json,sys;from box import *
o=[q for q in map(json.loads,open(D_+'/box.jsonl')) if q['name']=='cascade' and q['rule']=='max'][-1]['levels'];f=B['cascade'][0];a,b=o[-2],o[-1]
# box of the last level: centered at the deepest cell of the level before
X=a['x']+np.linspace(-5.5,5.5,12)*b['dx'];Y=a['y']+np.linspace(-5.5,5.5,12)*b['dy']
U=[];
for i in range(12):
    for j in range(12):
        dn.AUX[0]=None
        if depth(lambda v:f(v,X[i],Y[j]),N=1601)['cls']==UNR: U.append((i,j))
print('undecided at 1601 rays:',len(U),flush=True)
for i,j in U:
    r=[]
    for N,aux in ((3201,(.68,1e-3)),(6401,(.68,1e-3))):
        dn.AUX[0]=aux;q=depth(lambda v:f(v,X[i],Y[j]),N=N);r.append((N,q['cls'],round(q['D'],3)))
    open(D_+'/boxcheck.jsonl','a').write(json.dumps(dict(i=i,j=j,x=X[i],y=Y[j],r=r))+'\n')
R=[json.loads(l)['r'] for l in open(D_+'/boxcheck.jsonl')];D=np.array([[x[2] for x in r] for r in R]);print('classes',{(r[0][1],r[1][1]) for r in R},'D',D.min(),D.max(),'largest difference of the two grids',abs(D[:,0]-D[:,1]).max())
