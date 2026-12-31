from rocket_rays import *
for c in (800,1600):
    best=None
    for b in np.geomspace(.3,3,12):
        al=b*(2/c)/(c/2)
        r=axis(c,al)
        if r and (best is None or r[0]<best[1][0]): best=(b,r)
    b,r=best; print(f'c={c}: impact {b:.2f} R, length after meeting (t-c/2) {r[2]-c/2:.3f}, u at axis {r[1]:.3f}',flush=True)
