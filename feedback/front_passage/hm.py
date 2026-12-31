import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D,D+'/../core_reflection']; from state import get; from halfmap import *
if __name__=='__main__':
    ds=[float(q) for q in sys.argv[2].split(',')]; Ms=[float(q) for q in sys.argv[3].split(',')]; kx=[float(q) for q in sys.argv[4].split(',')]; lam=step(*(float(q) for q in sys.argv[5].split(',')))
    for key in sys.argv[1].split(','):
        c=get(key); c.prep([c.ph(d) for d in ds])
        for d in ds:
            for M in Ms:
                for kk in kx: test(c,d,lam,M,kk,sub=5)
