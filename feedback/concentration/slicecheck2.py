"""refine every run with (M-P)/l > 1 on a slice flagged untrapped"""
from main import *
D=[json.loads(l) for fn in('main.jsonl','perturb.jsonl') for l in open(fn)];B=[d for d in D if max(d['bmo_1']['notrap'],d['bmo_2']['notrap'])>1];print('runs',len(D),'flagged',len(B),[(d['fam'],d.get('eps'),d.get('p'),d.get('A'),d['N'],d['bmo_1']['notrap'],d['bmo_2']['notrap']) for d in B],flush=True)
for d in B:
    R,f=FAM[d['fam']];c=d.get('c',d.get('cray'));e=d.get('eps',-1e-9);N=1601;v,vp=clus(R,N,c,.1*abs(e)**.23*c);s=thr(v,vp,f(v))*(1+e);h=s*f(v)
    if 'p' in d: h=h+d['A']*np.where(v>c,np.maximum(v-c,0)**d['p'],0)*np.exp(-((v-c)/1.)**2)
    F=run(v,vp,h,st=2)
    for al in(1.,2.):
        S=slices(F,al,3,.03);print(d['fam'],e,d.get('p'),d.get('A'),'al',al,'untrapped max %.3f'%max(q[1] for q in S if q[9]<0),'with marginal sphere %.3f'%max([q[1] for q in S if q[9]>=0] or [0]),flush=True)
