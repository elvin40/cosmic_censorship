import json,glob,numpy as np,sys
for f in sorted(glob.glob('cont_*.jsonl'))+sorted(glob.glob('beta_*.jsonl')):
    L=[json.loads(l) for l in open(f)]; al=L[0]['al']; P=[o for o in L if 'wind' in o]
    n=[sum(r>0 for r in o['rates'])-1 for o in P]; cx=[round(o['wind'])-sum(r>(-.05 if 'be' in o else -.2) for r in o['rates']) for o in P]   # N; roots of the box that are not on the real axis
    sw=[(a['lam'],b['lam'],a['ext'],b['ext']) for a,b in zip(L,L[1:]) if a['ext']!=b['ext']]; last=L[-1]
    print(f,'points',len(L),'spectra',len(P),'N in',sorted(set(n)),'nonreal roots in box',sorted(set(cx)),'max |wind-integer| %.0e jump %.2f'%(max(abs(o['wind']-round(o['wind'])) for o in P),max(o['jump'] for o in P)),'| exterior changes',[tuple(round(x,4) if isinstance(x,float) else x for x in s) for s in sw],'| last lam %.5f lam* %.5f X %.1f b %.1e al %.3f A_C %.3f ext %s'%(last['lam'],last['lamstar'],last['X'],last['b'],last['al'],1-2*last['al']*last['lam'],last['ext']),'max |rate-1| %.0e'%max(min(abs(r-1) for r in o['rates']) for o in P),'rates first,last',np.round(P[0]['rates'],4),np.round(P[-1]['rates'],4),'fold',any(o.get('tlam',-1)>0 for o in L))
    if al<.01 or 'be' in L[0]: pass
    v=np.array([(o['lam'],o['X'],o['al']) for o in L if o['lam']/o['lamstar']<1.45]); 
    if len(v)>4:
        be=2*v[:,2]*v[:,0]; nu=np.sqrt(8*v[:,0]/(1-be)-1)/2; l=(np.sqrt(1+8*v[:,0])-1)/2; y=v[:,1]-np.log(1e4)/l; print('    slope of ln(central slope)/l against 1/nu (nu=sqrt(8lam/(1-be)-1)/2): %.4f, pi=3.1416'%np.polyfit(1/nu,y,1)[0])
