from hsearch import *
R=[json.loads(l) for l in open('hsearch.jsonl')]
for b in ('kink','logV'):
    r=[r for r in R if (r['t'],r['b'],r['x'],r['sd'])==('eig',b,.5,0)][0];c=np.array(r['c'])
    for N,n in ((640,16),(640,24),(640,48),(1280,48)): q=ob('eig',b,.5,c,N,n,1e-10);print(b,N,n,'(eig-1)/K %.4f eig %.5f K %.5f'%q[:3],flush=True)
