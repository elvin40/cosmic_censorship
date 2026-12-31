import csv,numpy as np
d={}
for q in csv.reader(open('gap.csv')): d.setdefault(q[0],{})[(q[1],int(q[2]))]=(float(q[5]),float(q[6]),float(q[7]),float(q[4].split('(')[-1].strip(')')))
C=[('dn',500),('dn',1000),('dn',2000),('dn',4000),('ev',500),('ev',1000),('ev',2000)]
print('line',*C)
for n,e in d.items(): print('%-10s'%n,*['%8.1e'%e[c][2] if c in e else '   -    ' for c in C],' thr dn/ev at largest common N: %.2e'%(e[('dn',1000)][3]/e[('ev',1000)][3]-1))
for c in C:
    z=np.array([e[c][2] for e in d.values() if c in e]);
    if len(z): print(c,'lines',len(z),'resolved both sides',np.isfinite(z).sum(),'median %.1e max %.1e'%(np.nanmedian(z),np.nanmax(z)))
