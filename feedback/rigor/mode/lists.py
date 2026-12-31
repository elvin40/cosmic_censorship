"""merge far.py results. args: stem nfields out"""
import sys,json
D=[json.load(open(f'{sys.argv[1]}_{j}.json')) for j in range(int(sys.argv[2]))]; L=[q for d in D for q in d['list']]; assert len({tuple(q[:3]) for q in L})==len(L)
for d in D: assert d['theta']==.95 and d['worst']<=.95 and d['outer']<=.95
if int(sys.argv[2])==4: assert any(q[:3]==[3,1,0] for q in L)
json.dump(dict(list=L),open(sys.argv[3],'w')); print(sys.argv[1],'points',len(L),'columns',sum(1 if q[1]==0 else 2 for q in L),'blocks',sum(d['blocks'] for d in D),'worst',max(d['worst'] for d in D),'outer',D[0]['MI'],D[0]['NI'],D[0]['outer'],'max m n',max(q[1] for q in L),max(q[2] for q in L))
