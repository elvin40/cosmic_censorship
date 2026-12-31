import json,collections,numpy as np
L=lambda p:[json.loads(l) for l in open(p)]
print('== gap'); g=L('gap.jsonl');print('errors',[(r['z'],r['error']) for r in g if 'error' in r][:4]);g=[r for r in g if 'gap' in r]
for k in ('u','c'):
    T={}
    for r in g:
        if r['z'][1]==k: T[(r['line'],r['z'][2])]=r
    for N in (251,501,1001,2001):
        q=[r for (l,n),r in T.items() if n==N]
        if q:
            a=np.array([[r['r'],r['b'],r['gap']] for r in q]);ok=np.isfinite(a).all(1);print(k,N,'lines',len(q),'both sides verified',ok.sum(),'median r %.2g b %.2g band %.2g, max band %.2g'%(*np.median(a[ok],0),a[ok,2].max()),'no verdict on one side:',[r['line'] for r,o in zip(q,ok) if not o])
        # class out of order: REG above threshold side, TRAP below, or unresolved outside the band
        bad=[(r['line'],[('%.1e'%x,c) for x,c in r['S'] if (x<0 and c==1) or (x>0 and c==0)][:3]) for r in q];bad=[b for b in bad if b[1]];iso=[(r['line'],['%.1e'%x for x,c in r['S'] if c==2 and np.isfinite(r['gap']) and (x<-r['r']*1.0001 or x>r['b']*1.0001)]) for r in q];iso=[b for b in iso if b[1]]
        if q: print('    verified class on the wrong side of the parameter threshold:',bad[:6],'| lines with unresolved runs outside the band',len(iso),iso[:4])
    f=[(T[(l,n)]['gap']/T[(l,m)]['gap'],l) for n,m in ((251,501),(501,1001),(1001,2001)) for (l,x) in T if x==n and (l,m) in T for _ in [0]]
    for n,m in ((251,501),(501,1001),(1001,2001)):
        f=[T[(l,n)]['gap']/T[(l,m)]['gap'] for (l,x) in T if x==n and (l,m) in T];f=[x for x in f if x==x]
        if f: print('  ',k,n,'->',m,'factor of the band: median %.1f min %.2g, lines with factor<1: %d of %d'%(np.median(f),min(f),sum(x<1 for x in f),len(f)))
for l in ('control','rand3','ker','rnd9','pair','inner','power0.80','rnd14','rand1'): print(l,[(r['z'][1:],'%.1e %.1e'%(r['r'],r['b'])) for r in sorted(g,key=lambda r:r['z'][1:]) if r['line']==l])
print('== outcomes');o=L('outcomes.jsonl');print('errors',[(r['z'],r['error']) for r in o if 'error' in r][:4]);o=[r for r in o if 'cls' in r]
for nm in ('adv','L','two'):
    q=[r for r in o if r['z'][0].startswith(nm)];
    if not q: continue
    U=[r for r in q if r['n'][2]];print(nm,'lines',len(q),'changes',collections.Counter(r['changes'] for r in q),'runs REG,TRAP,UNR',np.sum([r['n'] for r in q],0),'lines with unresolved',len(U));e=np.abs(np.concatenate([r['unres'] for r in U])) if U else np.zeros(1);print('   unresolved offsets |s/s*-1|: median %.1e max %.2g; unresolved below threshold %d'%(np.median(e),e.max(),sum(x<0 for r in U for x in r['unres'])))
    # unresolved runs with verified trapped on both sides vs next to the change
    w=[r['z'][0] for r in U if '1' in r['cls'].split('2')[0] or any(a=='1' for a in r['cls'][:r['cls'].index('2')])];print('   lines with an unresolved run above a verified trapped one',len(w),w[:8])
    if nm!='adv': [print('   ',r['z'],r['cls'],['%.1e'%x for x in r['unres']][:8]) for r in q]
print('== convexity');c=L('convexity.jsonl');print('errors',[(r['z'],r['error']) for r in c if 'error' in r][:4]);D={tuple(r['z']):r for r in c}
for k in ('far','near','echo'):
    for x in (.9,.99,.999,.9999):
        a=[];un=0
        for s in range(40):
            z=[D.get((k,s,x,N)) for N in (401,801,1601)]
            if z[0] is None: continue
            y=[r for r in z if r and 'gap' in r][-2:]
            if len(y)<2 or abs(y[0]['gap']-y[1]['gap'])>.05*abs(y[1]['gap'])+1e-4: un+=1;ng=[r['gap'] for r in y];continue
            a.append((y[1]['gap'],s,y[1]['v'],y[1]['Kmid'],y[1]['z'][3],y[0]['gap']))
        if a or un: a.sort();print(k,x,'resolved',len(a),'unresolved',un,'smallest gap',a[0] if a else '','negative',sum(t[0]<0 for t in a),'negative at any resolution',[(z[1],z[3],'%.1e'%r['gap']) for z,r in D.items() if z[0]==k and z[2]==x and r.get('gap',1)<0][:6])
