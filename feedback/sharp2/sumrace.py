import re,sys,numpy as np
D={};k=None
for l in open('race2_a.log'):
    if l[0]!=' ': k=tuple(l.split()[i] for i in (0,2,4,6));D[k]=[]
    else:
        q=l.replace(",","").split();D[k].append((float(q[1]),float(q[3]),float(q[5]),float(q[9]),float(q[-1])))
for k,d in D.items():
    a=np.array(d)
    if len(a)==0: print(k,'no cone');continue
    g=a[a[:,2]<5];print('%-14s N %s s0 %.6f V %.4f | cones %d, no trapping before s_y on %d, V-y %.4f..%.4f, s_y/s0-1 down to %.0e | rho %.3f..%.3f | P %.2f..%.2f'%(k[0],k[1],float(k[2]),float(k[3]),len(a),(a[:,2]>5).sum(),a[0,0],a[-1,0],a[-1,1],*((g[:,2].min(),g[:,2].max()) if len(g) else (0,0)),a[:,4].min(),a[:,4].max()))
