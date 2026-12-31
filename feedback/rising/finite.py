"""Echoing interiors with rising K_c and FINITE smoothness at C: h=analytic+y^e*(oscillation), e=<a>/(1-<a>). Their exterior from the analytic part at C (the y^e part put to 0 for x>1)."""
from ext import *
L=[]
for l in open('st/HT.jsonl'):
    x=json.loads(l)
    if 'log' in x: L+= [(z[2],z[1],z[4],x['sd'],j) for j,z in enumerate(x['log']) if z[4]>.01]
L.sort(reverse=True); print('rising alternating points on homotopy paths: total',len(L),'top <a>,P,min rate:',L[:5]); print({t:sum(z[0]>t for z in L) for t in (.5,2/3,.75,.8)})
def test(n,u,alt):
    K=(len(u)-2)//2; 
    for nt in (max(6*K,64),max(8*K,96)):
        s=G(K,nt,alt); q=s.info(u); am=q['am']; w,E=ext(s,u,.004,rtol=1e-8,n1=14); mu=max([(1-y[3]/y[2]).max() for _,y in E],default=np.nan)
        print(n,'nt',nt,'P %.4f <a> %.4f e %.3f kap %.3f c %.2e raw %.1e rate min %.4f mean %.4f'%(q['P'],am,am/(1-am),q['kap'],q['c'],q['r'],q['rmin'],q['rmean']),'| amax %.3f mu on C %.4f ym %.3f | exterior:'%(q['amax'],q['amax']/(1+q['amax']),q['ym']),w,'max mu %.4f eta %.2e'%(mu,E[-1][0]) if E else '',flush=True)
for l in open('st/HT.jsonl'):
    x=json.loads(l)
    if 'u' in x and x['q']['rmin']>.005 and x['q']['am']>.3: test('HT_%d'%x['sd'],np.array(x['u']),True)
for l in open('st/refc.jsonl'):
    x=json.loads(l)
    if x['name'] in ('known2','CT_37','CT_1'): 
        for z in x['rows']: test(x['name']+'_K%d'%z['K'],np.array(z['u']),True)
