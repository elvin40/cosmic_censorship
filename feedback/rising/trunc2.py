"""residual r(y) of the closest candidates with accurate extrapolation to C (yc=3e-6): a true term scales as y^e"""
from gen import *; import json; from multiprocessing import get_context
P={x['name']:x['rows'][-1] for x in map(json.loads,open('st/push.jsonl')) if x['rows']}; R={x['name']:x['rows'][-1] for x in map(json.loads,open('st/refc.jsonl')) if x['rows']}; H={x['sd']:x for x in map(json.loads,open('st/HT.jsonl')) if 'u' in x}
C=[('L_33',P['L_33']['u']),('T_31',P['T_31']['u']),('known4',R['known4']['u']),('known2',R['known2']['u']),('sol 2',json.load(open('st/ref_NL_53.json'))[-1]['u']),('sol 3',json.load(open('st/ref_HT_22.json'))[-1]['u'])]
def job(c):
    n,u=c; u=np.array(u); u=pad(u,20) if len(u)>42 and n[:3]!='sol' else u; K=(len(u)-2)//2; s=G(K,6*K,True,oC=30,yc=3e-6); L=s.march(u[:,None],[90],keep=True); w=np.array([q[0] for q in L]); X=np.array([q[1][0][:,0] for q in L]); y=(1-X/X[-1]).max(1); w2=w[np.argmax(y<=s.yc)]; o=[]
    for ym in (.05,.1,.15,.2,.25,.3): Rr,inf,_=s.res(u[:,None],w[np.argmax(y<=ym)],w2); r=np.linalg.norm(Rr); am=inf[0]['am']; e=am/(1-am); o.append((ym,r,r/ym**e/s.den(u),inf[0]['last']))
    return n+' e %.3f: '%e+' | '.join('y %.2f r %.2e c %.2e last %.0e'%z for z in o)+' | slope between .15 and .25: %.2f'%(np.log(o[4][1]/o[2][1])/np.log(.25/.15))
if __name__=='__main__':
    with get_context('fork').Pool(3) as p:
        for r in p.imap(job,C): print(r,flush=True)
