"""merge the per-field results of far.py into the column lists; checks completeness"""
import json
for name,js in (('far2',range(4)),('far2s',range(2))):
    D=[json.load(open(f'{name}_{j}.json')) for j in js]; L=[q for d in D for q in d['list']]; assert len({tuple(q[:3]) for q in L})==len(L); assert all(len(json.load(open(f'{name}_{j}.json.part')))==4 for j in js)
    if name=='far2': assert any(q[:3]==[3,1,0] for q in L)       # the gauge unit vector needs its own x_e
    json.dump(dict(list=L),open(f'list_{name}.json','w')); print(name,'points',len(L),'columns',sum(1 if q[1]==0 else 2 for q in L),'blocks',sum(d['blocks'] for d in D),'largest accepted bound',max(d['worst'] for d in D),'outer',[ (d['MI'],d['NI'],round(d['outer'],4)) for d in D][:1],'max m',max(q[1] for q in L),'max n',max(q[2] for q in L))
import random; random.seed(5); L=json.load(open('list_far2.json'))['list']; A=[q for q in L if q[1]<=1 and q[2]<90]; json.dump(dict(list=random.sample(A,110)),open('res/low.json','w')); json.dump(dict(list=random.sample(json.load(open('list_far2s.json'))['list'],50)),open('res/sharp.json','w')); json.dump(dict(list=random.sample(L,100)),open('res/new.json','w')); print('low points',len(A))
