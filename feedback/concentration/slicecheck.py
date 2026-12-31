"""slices with M-P>=l but no sphere r_v<=0: artifacts of the slice integration?"""
from main import *
R,f=FAM['pulse pair'];c=4.050102680053115
for N,st in((1601,4),(1601,2)):
    v,vp=clus(R,N,c,.1*.1**.23*c);s=thr(v,vp,f(v),1e-9);F=run(v,vp,s*1.1*f(v),st=st);H=F['H']
    for h in(.1,.03):
        S=slices(F,1.,st*0+3,h);print(N,st,h,'H',H,[(q[0],'%.2f'%q[1],'%.3g'%q[2],'%.1f %.1f'%q[3:5],'mu %.2f'%F['mu'][min(int(q[3]),H-1),int(q[4])],'%.1f'%q[9]) for q in S if q[1]>.7],flush=True)
