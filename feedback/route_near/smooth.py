"""full-grid eigenvalues with eigenvector tail below TAIL, sorted by rate. args: sol M steps kinds"""
import json,sys,os
D=os.path.dirname(os.path.abspath(__file__))+'/data/'; T=float(os.environ.get('TAIL','1e-6'))
for q in sys.argv[4].split(','):
    k,l=q.split(':'); f=D+'spec_%s_%s%s_M%s_s%s.json'%(sys.argv[1],k,l,sys.argv[2],sys.argv[3])
    if os.path.exists(f): r=[z for z in json.load(open(f)) if z[2]<T]; print(sys.argv[1],q,'M',sys.argv[2],' '.join('%+.4f(%.3f;%.0e)'%tuple(z) for z in r[:7]))
