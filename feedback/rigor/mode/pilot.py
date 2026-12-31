from cols import *
import random; random.seed(3); s=Cols(json.load(open(sys.argv[1]))); s.setcore(s.c['core']); print([(a,float(b)) for a,b in s.tails]); R=[]
P=[(3,1,0),(0,0,3),(1,0,0),(3,1,7),(2,0,2),(3,1,14),(0,0,15),(1,16,41),(0,24,45),(2,4,7),(1,30,60),(3,21,50),(1,40,120),(3,3,90)] if not SHARP else [(0,0,1),(1,0,0),(0,0,7),(1,2,5),(1,16,41),(0,24,45),(1,30,60)]
for q in P:
    for ph in ((0,) if q[1]==0 else (0,1)): r=s.column(*q,ph); R.append(r); print(r,flush=True)
print('Zmax',max(r['Z'] for r in R),'Bmax',max(r['B'] for r in R))
