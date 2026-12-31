"""summary of <family>_<N>.jsonl. A 'threshold' = zoom with depth gain D-base >= 5 and fitted slope of D on both sides. A 'flat' maximum = gain < 1 (smooth maximum of D). 'open' = none of these: listed for a look by hand.
width law: median relative width of {D > base+d} for d = 2..10; its logarithmic slope is -lambda (2.674 for the codimension-one threshold)."""
import json,sys,glob,os
import numpy as np
D_=os.path.dirname(os.path.abspath(__file__));N=sys.argv[1] if len(sys.argv)>1 else '801';tot=[0]*4
print('family shapes evals_line undecided overflow | thresholds slope(-) slope(+) max depth | flat | open')
ALLW=[]
for f in sorted(glob.glob(f'{D_}/*_{N}.jsonl')):
    O=list({(q:=json.loads(l))['k']:q for l in open(f)}.values());bad=[o for o in O if 'err' in o];O=[o for o in O if 'line' in o];n=[x for o in O for x in o['line']];T=[];F=0;Op=[]
    for o in O:
        for p in o['peaks']:
            g=p['D']-p['base'];l=p['law'];p['k']=o['k']
            if g>=5 and l[0] and l[1] and min(l[0][0],l[1][0])>.3: T.append(p)
            elif g<1 or p['D']<0: F+=1
            else: Op.append(p)
    a=np.array([[p['law'][0][0],p['law'][1][0]] for p in T]) if T else np.full((1,2),np.nan)
    print('%-9s %3d(%d err) %5d %3d %4d | %3d  %.3f+-%.3f  %.3f+-%.3f  D %.1f gain %.1f | %d | %d'%(os.path.basename(f)[:-10],len(O),len(bad),len(n),sum(x[1]==2 for x in n),sum(x[1]==3 for x in n),len(T),np.median(a[:,0]),a[:,0].std(),np.median(a[:,1]),a[:,1].std(),max([p['D'] for p in T],default=np.nan),max([p['D']-p['base'] for p in T],default=np.nan),F,len(Op)))
    for p in Op: print('      open: k=%d kind=%d p=%.7g D=%.2f base=%.2f law=%s widths=%s cls=%s V=%.3g conv=%s'%(p['k'],p['kind'],p['p'],p['D'],p['base'],[x and round(x[0],3) for x in p['law']],['%.0e'%x if x else None for x in p['width'].values()],p['cls'],p['V'],p['conv']))
    ALLW+=[[(p['width'][d] or np.nan) for d in ('2','4','6','8','10')] for p in T if p['kind']==-1 or 1]
    for o in bad: print('      error',o['k'],o['err'])
W=np.array(ALLW);d=np.arange(2,11,2);
if len(W):
    s=[];
    for w in W:
        ok=np.isfinite(w)&(w<1e-5)
        if ok.sum()>=3: s.append(np.polyfit(d[ok],np.log(w[ok]),1)[0])
    print('width law: slope of log width against depth, median %.3f, quartiles %.3f %.3f, n=%d (threshold: -2.674; stable end: 0)'%(np.median(s),*np.percentile(s,[25,75]),len(s)))
