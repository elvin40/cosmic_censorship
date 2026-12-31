import json,numpy as np
R=[]
for l in open('ident.log'):
    if ' n ' not in l: continue
    f=l.split()[0]; d=json.loads(l[l.index('{'):]); R.append((f,d))
print(len(R),'solutions analysed'); Z=[(f,d) for f,d in R if d['amp']>.05 and not f.startswith('ref')]
df=np.array([d['killing_defect'][2] for _,d in Z]); nx=np.array([d['killing_defect'][1] for _,d in Z]); m=np.array([d['m'] for _,d in Z]); dv=np.array([abs(d['psi']*np.cos(d['phase'])-d['psi_formula']) for _,d in Z]); ks=np.array([abs(d['kappa'][0]-d['kappa'][1]) for _,d in Z])
print('nonflat (amp>0.05):',len(Z)); 
for a,b in ((0,1e-5),(1e-5,1e-4),(1e-4,1e-3),(1e-3,1e-2)):
    q=(m>=a)&(m<b)
    if q.any(): print(f'residual {a:.0e}-{b:.0e}: {q.sum()} solutions; Killing defect median {np.median(df[q]):.2g} max {df[q].max():.2g}; next singular value min {nx[q].min():.2g}; |psi cos-formula| median {np.median(dv[q]):.1e} max {dv[q].max():.1e}; |kN-kS| max {ks[q].max():.1e}')
i=np.argsort(-df)[:12]
for k in i: print(Z[k][0],{a:Z[k][1][a] for a in ('kappa','psi','phase','psi_formula','killing_defect','m','amp','D')})
h,e=np.histogram([np.mean(d['kappa']) for _,d in Z],bins=np.r_[0,.55,.615,.625,.635,.65,.664,.669,.7,.9,1.1,3]); print('kappa histogram',list(zip(np.round(e[:-1],3),np.round(e[1:],3),h)))
