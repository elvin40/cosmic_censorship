"""number of multipliers (modulo constants) with rate>1 along eps, from the logs path_*.log (7 leading multipliers printed)"""
import re,sys,glob
for f in sorted(glob.glob('../amplitude_branch/path_*.log')):
    if 'STOPPED' in f: continue
    out=[]
    for l in open(f):
        if l.startswith('eps') and '|' in l:
            e=float(l.split()[1]); r=[float(x) for x in re.findall(r'([+-]\d+\.\d+)\(',l.split('|')[1])]; n=sum(x>1 for x in r); n0=sum(x>0.003 for x in r)
            if not out or out[-1][1]!=n: out.append((e,n,'>=7' if n==7 else ''))
    print(f.split('/')[-1],'changes of #(rate>1):',' '.join('%.3f:%d%s'%o for o in out))
