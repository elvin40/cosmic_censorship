import json,glob
R=[]
for f in glob.glob('st/ref_*.json'):
    o=[z for z in json.load(open(f)) if 'q' in z]
    if o: R.append((f[7:-5],o))
def key(o): q=o[-1]['q']; return (round(q['P'],1),round(q['am'],2),round(abs(q['kap']),2))
C={}
for n,o in R: C.setdefault((o[-1]['K'],)+key(o),[]).append((n,o))
for k,v in sorted(C.items(),key=lambda x:(-x[0][0],x[1][0][1][-1]['q']['c'])):
    n,o=min(v,key=lambda z:z[1][-1]['q']['c']); q=o[-1]['q']; print(len(v),n,'K%d P %.6f a %.6f k %.6f min %.4f mean %.3f sv %s'%(o[-1]['K'],q['P'],q['am'],q['kap'],q['rmin'],q['rmean'],o[-1]['sv']),'c',['%.0e'%z['q']['c'] for z in o],'tail',['%.0e'%z['q']['tail'] for z in o],[round(z['q']['P'],4) for z in o],'amax %.3f'%q['amax'])
