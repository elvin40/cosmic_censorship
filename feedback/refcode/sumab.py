"""Summary of ab.jsonl: a value counts if two grids (N, about 2N) pass max|c|<0.01 and agree to 2 % (absolute 0.02 for co, coa); else unresolved."""
import json,sys,collections
D={tuple(r['z']):r for r in map(json.loads,open('ab.jsonl'))}
import os
if os.path.exists('ab_extra.jsonl'):          # second pass: other grids replace the first pass for that line and amplitude
    X=[json.loads(l) for l in open('ab_extra.jsonl')];ks={tuple(r['z'][:2]) for r in X if 'co' in r};D={k:r for k,r in D.items() if k[:2] not in ks};D.update({tuple(r['z']):r for r in X});Z=sorted({k[:2] for k in D},key=lambda k:(-k[1],k[0]))
print('errors',[(k,r['error']) for k,r in D.items() if 'error' in r][:5],'rows',len(D))
def pair(k):
    o=[D[k+(N,)] for N in (401,801,1601,3201) if k+(N,) in D];g=[r for r in o if 'co' in r];return o,g[-2:] if len(g)>1 else None
for q,idx in (('r_1e-06',0),('ra_1e-06',0),('r_0.02',0),('ra_0.02',0),('r_0.3',0),('ra_0.3',0),('co',0),('coa',0),('br',0)):
    for e in sorted({k[1] for k in Z},reverse=True):
        ok=[];bad=[]
        for k in Z:
            if k[1]!=e: continue
            o,g=pair(k)
            if g is None: bad.append(k[0]);continue
            a,b=g[0][q][0],g[1][q][0]
            if a==float('inf') and b==float('inf'): continue
            (ok if abs(a-b)<=.02*max(1,abs(b)) else bad).append((k[0],a,b,g[1][q][1:]) if abs(a-b)<=.02*max(1,abs(b)) else (k[0],a,b))
        ok.sort(key=lambda t:t[2]);print('%-8s 1-s/s*=%.0e resolved %2d min %s'%(q,e,len(ok),'%.5f (coarser grid %.5f) line %s at %s'%(ok[0][2],ok[0][1],ok[0][0],['%.4g'%x for x in ok[0][3]]) if ok else '-'),('max %.4f %s'%(ok[-1][2],ok[-1][0])) if q=='br' and ok else '','| unresolved',len(bad),bad[:6] if len(sys.argv)>1 else [b if isinstance(b,str) else b[0] for b in bad][:7])
print('second derivative <=0 anywhere (K>1e-9):',[(k,r['neg']) for k,r in D.items() if r.get('neg')][:12])
