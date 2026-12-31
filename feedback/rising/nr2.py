from nakedrise import *; import nakedrise as nr; from multiprocessing import get_context
nr.s=s=G(12,96,True,ym=.33)
def job(a):
    sm,k,P=a; u=field(k,P,sm)
    try: q=s.info(u)
    except Exception: return str(a)+' no interior'
    w='-'
    if q['rmin']>0: w,E=ext(s,u,.004,rtol=1e-7,n1=12); w=w+' eta %.1e'%(E[-1][0] if E else 0)
    return 'width %.1f k %.2f P %.1f <a> %.3f e %.2f min rate %.3f c %.2f amax %.3f '%(sm,k,P,q['am'],q['am']/(1-q['am']),q['rmin'],q['c'],q['amax'])+w
if __name__=='__main__':
    T=[eval(x) for x in sys.argv[1:]]
    with get_context('fork').Pool(1) as p:
        for r in p.imap(job,T): print(r,flush=True)
