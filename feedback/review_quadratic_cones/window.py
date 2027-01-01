"""common interval of c^2 over all phases, from logs/angles_*.log"""
import re,glob
for f in sorted(glob.glob('logs/angles_*.log')):
    R=[]
    for l in open(f): t=float(re.search(r'tau +([-+\d.]+)',l)[1]); a,b=map(float,re.search(r'in \(([\d.]+),([\d.]+)\)',l).groups()); e=float(re.search(r'rate-0 solution\) ([\d.]+)',l)[1]); z=re.search(r'rho_c (\[.*?\])',l)[1]; R.append((t,a,b,e,z))
    L=max(R,key=lambda r:r[1]); U=min(R,key=lambda r:r[2]); print(f,'largest lower bound %.3f at %+.2f, smallest upper bound %.3f at %+.2f:'%(L[1],L[0],U[2],U[0]),'common constant' if L[1]<U[2] else 'NO common constant','| tau .25-.75: cos2 E2 max %.3f'%max(r[3] for r in R if .2<r[0]<.8),'zeros',[r[4] for r in R if .24<r[0]<.76])
