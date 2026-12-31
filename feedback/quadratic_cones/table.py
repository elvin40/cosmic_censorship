"""summary of logs/<prefix>_<name>.log: width W (row = candidate, columns = phases), and (lambda1-lambda2)H"""
import re,sys,collections
pre=sys.argv[1]
for nm in sys.argv[2:]:
    T=collections.OrderedDict(); R=[]
    for l in open('logs/%s_%s.log'%(pre,nm)):
        m=re.match(r'\s+(\S+)\s+(\(.*?\))\s+W\s+(\S+)\s+rate>= (\S+) gamma (\S+) cos\(l,left\) (\S+)',l)
        if m: T.setdefault(m[1]+m[2],[]).append((float(m[3]),float(m[4]),float(m[6]),float(m[5])))
        elif 'rates' in l: R.append(l.split('[')[1].split(']')[0].split()[:2])
    print(nm,'rates',R[0])
    for k,v in T.items(): print('  %-24s'%k,' '.join('%5.1f'%a[0] if a[0]>=0 else '   - ' for a in v),' min cos %.2f rate>= %.2f..%.2f'%(min(a[2] for a in v),min(a[1] for a in v),max(a[1] for a in v)))
