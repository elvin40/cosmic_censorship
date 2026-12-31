"""is the residual of the closest candidates a true non-analytic part? vary order oC and matching depth; true part: c independent of both. Controls: solutions 1,2 (c -> 0)."""
from gen import *; import json
P={x['name']:x['rows'][-1] for x in map(json.loads,open('st/push.jsonl')) if x['rows']}; R={x['name']:x['rows'][-1] for x in map(json.loads,open('st/refc.jsonl')) if x['rows']}
ref=lambda f:json.load(open('st/ref_%s.json'%f))[-1]['u']
C=[('L_33',P['L_33']['u']),('T_31',P['T_31']['u']),('known4',R['known4']['u']),('known2',R['known2']['u']),('sol2 itself',ref('NL_53')),('sol3 itself',ref('HT_22'))]
for n,u in C:
    u=np.array(u); u=pad(u,20) if len(u)>42 and n[:3]!='sol' else u; K=(len(u)-2)//2; o=[]
    for oC,ym in ((12,.05),(18,.05),(18,.1),(18,.15),(26,.15),(26,.2),(34,.2),(34,.25)):
        s=G(K,6*K,True,ym=ym,oC=oC); s.lines(u); d=1e-7
        # force the depth ym: series truncation is then visible as 'mx'
        L=s.march(u[:,None],[60],keep=True); w=np.array([q[0] for q in L]); X=np.array([q[1][0][:,0] for q in L]); y=(1-X/X[-1]).max(1); w1=w[np.argmax(y<=ym)]; w2=w[np.argmax(y<=3e-4)]; s.ymc=ym; Rr,inf,_=s.res(u[:,None],w1,w2); q=inf[0]; am=q['am']; r=np.linalg.norm(Rr); o.append('(%d,%.2f) r %.1e c %.2e last %.0e'%(oC,ym,r,r/ym**(am/(1-am))/s.den(u),q['last']))
    print(n,' | '.join(o),flush=True)
