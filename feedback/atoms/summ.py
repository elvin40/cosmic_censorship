"""Summary of res/N_*.npz: worst violations over pairs. summ.py N tol"""
import numpy as np,glob,sys
N,tol=sys.argv[1],float(sys.argv[2]);nm=open('names_%s.txt'%N).read().split('\n');F=sorted(glob.glob('res/%s_*.npz'%N));X=np.array([np.load(f)['O'] for f in F])
ok=np.isfinite(X[:,:,0]).mean(0);m=np.nanmax(X,0);q=np.nanquantile(X,.9,axis=0);print('pairs',len(F))
nz=np.isfinite(X[:,:,0])
for c,t in ((0,'CONVEX'),(1,'CONCAVE')):
    i=[k for k in np.argsort(m[:,c]) if m[k,c]<tol and m[k,1-c]>.5 and ok[k]>.5];print('\n%s: %d survivors  name | -min/max second difference | relative to increments | quasi | share of pairs defined'%(t,len(i)))
    for k in i: print('%-34s %.1e %.1e %.1e %.2f'%(nm[k],m[k,c],m[k,c+2],m[k,c+4],ok[k]))
for c,t in ((4,'QUASI-CONVEX only'),(5,'QUASI-CONCAVE only')):
    i=[k for k in np.argsort(m[:,c]) if m[k,c]<tol and m[k,c-4]>=tol and ok[k]>.5];print('\n%s %d'%(t,len(i)));[print('%-34s quasi %.1e, convexity violation %.1e'%(nm[k],m[k,c],m[k,c-4])) for k in i]
