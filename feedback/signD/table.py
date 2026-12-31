"""Candidate inequality r1 >= lam_Q/(1+<a>) and the background inequality lam_Q > 1-<a>^2, on every resolved background (two finest steps agree to 3% in r1, lamQ)."""
import json,glob,numpy as np
from scipy.stats import spearmanr
D={}
for f in ('corr.jsonl','strong.jsonl','attack.jsonl','attack2.jsonl'):
    for l in open(f):
        r=json.loads(l)
        if r['stat']=='ok': D.setdefault(r['name'],{})[r['d']]=r
S={}
for l in open('survey.jsonl'): r=json.loads(l); S.setdefault(r['name'],{})[r['d']]=r
q={}
for l in open('qnorm.jsonl'): r=json.loads(l); q[r['name'],r['d']]=r
rows=[];un=[]
for n,v in D.items():
    k=sorted(v)[:2]
    if len(k)<2: continue
    a,b=v[k[0]],v[k[1]]
    if all(abs(a[x]-b[x])<=.03*abs(a[x]) for x in ('r1','lamQ','CE')): rows.append((n,a['a'],a['supmu'],a['M'],a['CE'],a['r1'],a['lamQ'],a['lamh']))
    else: un.append(n)
for n,v in S.items():
    if n.startswith('path') or n.startswith('css'): r=v[min(v)]; rows.append((n,r['a'],r['supmu'],float(n.split()[1])*2.187 if n[0]=='p' else np.nan,r['CE'],r['r1'],q[n,.025]['lamQ'],np.nan))
for n,K,r1,l in (('css n=4',.80935,1.39945,1.907),('css n=5',.83951,1.44046,2.044),('css n=6',.86151,1.47007,2.1598),('css n=7',.87824,1.49243,2.2589),('css n=8',.89138,1.50990,2.3456),('css n=14',.93415,1.56619,2.7022)): rows.append((n,K,np.nan,np.nan,(1+K)/2,r1,l,np.nan))
rows.sort(key=lambda r:r[5]/r[6]*(1+r[1]))
for r in rows: print('%-16s <a> %.3f supmu %.2f M %.2f CE %.2f | r1 %.3f lamQ %.3f | r1/lamQ %.3f  r1(1+<a>)/lamQ %.3f | lamQ-(1-a^2) %+.3f | r1-CE %+.3f'%(r[:7]+(r[5]/r[6],r[5]/r[6]*(1+r[1]),r[6]-1+r[1]**2,r[5]-r[4])))
print('unresolved',un); A=np.array([r[1:7] for r in rows if not r[0].startswith('css')],float); print(len(A),'alternating; Spearman with r1:',{k:round(spearmanr(A[:,j],A[:,4])[0],3) for j,k in enumerate(('a','supmu','M','CE'))},'lamQ',round(spearmanr(A[:,5],A[:,4])[0],3))
A=np.array([(r[1],r[4],r[5],r[6]) for r in rows],float); print(len(A),'all; Spearman with r1: a %.3f CE %.3f lamQ %.3f'%tuple(spearmanr(A[:,j],A[:,2])[0] for j in (0,1,3)))
sg=A[:,2]>np.maximum(A[:,1],1-A[:,0]); 
for nm,p in (('lamQ/(1+a)>max(CE,1-a)',A[:,3]/(1+A[:,0])>np.maximum(A[:,1],1-A[:,0])),('lamQ>max(CE,1-a)',A[:,3]>np.maximum(A[:,1],1-A[:,0])),('a>1/3',A[:,0]>1/3+1e-3)): print(nm,'agrees with r1>max(CE,1-a) in',int((p==sg).sum()),'of',len(sg),'false positive',int((p&~sg).sum()))
