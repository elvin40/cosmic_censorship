import numpy as np,glob,sys
N,tol=sys.argv[1],float(sys.argv[2]);nm=open('names_321.txt').read().split('\n');F=sorted(glob.glob('resd/%s_*.npz'%N));X=np.array([np.load(f)['O'] for f in F]);m=np.nanmax(X,0);ok=np.isfinite(X[:,:,0,0]).mean(0);print(len(F),'pairs')
for z in (0,1):
    for c in (0,1):
        i=[k for k in np.argsort(m[:,z,c]) if m[k,z,c]<tol and ok[k]>.3 and m[k,z,1-c]>1e-3][:45];print('\nd/d%s %s:'%('yv'[z],('convex','concave')[c]));print('; '.join('%s %.0e(%.0e)'%(nm[k],m[k,z,c],m[k,z,c+2]) for k in i))
