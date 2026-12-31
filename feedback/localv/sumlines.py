import json,collections
R=[json.loads(l) for l in open('lines2.jsonl')];R=[r for r in R if r['ok'] and r['c']<.01];print(len(R),'runs resolved')
for key in ('V','V1','Gn','Gw','S2','w2'):
    for rad in (True,False):
        for N in (301,601):
            o={}
            for e in (.5,.1,1e-2,1e-4,1e-6):
                a=[(r[key][0],r['k'],r['q'],*r[key][1:]) for r in R if r['e']==e and r['N']==N and (r['q']==0)==rad];o[e]=min(a)
            print(key,'line through 0' if rad else 'general','N',N,{e:tuple(z) for e,z in o.items()})
