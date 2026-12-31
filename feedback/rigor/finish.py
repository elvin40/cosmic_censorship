"""after the full run: every column of a list present, maxima of Z and B. args: LIST theta files..."""
import sys,json,glob
L=json.load(open(sys.argv[1]))['list']; need={(q[0],q[1],q[2],p) for q in L for p in ((0,) if q[1]==0 else (0,1))}; R={}
for f in sys.argv[3:]:
    t=open(f).read(); 
    for r in (json.loads(t) if t.startswith('[') else [json.loads(x) for x in t.split('\n') if x.endswith('}')]): R[r['j'],r['m'],r['n'],r['ph']]=r
miss=need-set(R); U=[R[k] for k in need if k in R]; Z=max(max(r['Z'] for r in U),float(sys.argv[2])); B=max(r['B'] for r in U); print('needed',len(need),'missing',len(miss),'Z',Z,'B',B,'COMPLETE' if not miss and Z<1 else 'NOT COMPLETE')
