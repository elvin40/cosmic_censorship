"""Mass at the maximum of mu at the stop, for stop values mu=0.99, 1-1e-3, 1-1e-4; lines where the 0.99 mass drops."""
from lines import *
def j(a): l,N,x,mt=a;R,f=L[l];r=grid(R,N);q=run(r,x*f(r),mt);return '%d:%.4f(r%.3f)'%(q[0],q[4],q[3])
if __name__=='__main__':
    MT=(.99,1-1e-3,1-1e-4)
    with Pool(8) as p:
        for l,c in (('L4',.98340),('L6',.8811),('L8',.9945),('L14',.9683),('L3',1.00006)):
            X=[c*x for x in (1.003,1.01,1.03,1.06,1.09,1.12,1.15,1.18,1.21,1.25,1.3,1.4,1.6,2.,2.5,3.)]
            for N in (1200,2400):
                o=p.map(j,[(l,N,x,m) for x in X for m in MT],1);print(l,N);[print('  s/s* %.3f '%(x/c),' '.join(o[3*i:3*i+3])) for i,x in enumerate(X)];sys.stdout.flush()
