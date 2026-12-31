from upper import *
for n in P:
    q=run(n,60.,1.02,False);ok=q[:,1]>=1.002;f=np.flatnonzero(np.diff(np.r_[0,ok.astype(int),0]));print(n,'no regular solution for s/s* in',[(round(q[a,0],3),round(q[b-1,0]*1.02,1)) for a,b in zip(f[::2],f[1::2])],'max %.3f'%q[:,1].max(),q[f[0]].round(3) if len(f) else '',flush=True)
