"""Non-spherical rates on the self-similar solutions (css:K) and on the solutions with drift (dr:file:nt:ne:k). Operators of route_near/near.py; static lines x=1-sg, period map over one full period.
usage: other.py background M,M,.. steps kinds [klist]. appends to other.jsonl"""
import sys,os,json; sys.dont_write_bytecode=True
SH=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[SH+'/../route_near',SH+'/../ladder',SH+'/../../step4']
os.environ.setdefault('NORM','.001,.2')
from orth import *
class Bg(Op):
    """1-periodic background in tau; every field including w is periodic (no sign change)"""
    def __init__(s,b,M):
        s.b=b; s.M=M; y,s.sg=radau(M); V=Ch.chebvander(y,M-1); s.Vi=np.linalg.inv(V); s.Ds=V@np.r_[2*Ch.chebder(np.eye(M)),np.zeros((1,M))]@s.Vi; s.V=V; s.H=b['H']; s.nt=nt=len(b['W']); s.k=np.fft.fftfreq(nt,1/nt); s.f={k:np.fft.fft(b[k],axis=0)/nt for k in ('W','x','xs','xt','G','B','m','w')}
    def at(s,t): e=np.exp(2j*np.pi*s.k*t); q={k:np.real(e@v) for k,v in s.f.items()}; q['D']=s.Ds/q['xs'][:,None]; return q
def css(K,M):
    import importlib.util as iu; q=iu.spec_from_file_location('step4modes',SH+'/../../step4/modes.py'); mo=iu.module_from_spec(q); q.loader.exec_module(mo); background=mo.background
    from scipy.optimize import brentq
    so,xc=background(K); y,sg=radau(M); x=1-sg; o=[]
    for z in x*xc: Y=so.sol(60. if z>=xc*(1-1e-15) else brentq(lambda q:so.sol(q)[0]-z,0,60,xtol=1e-14)); o.append((Y[1]/z*xc,Y[2],Y[3]))
    w,g,B=np.array(o).T; c=2*xc; g,B=g/c,B/c; one=np.ones((1,M)); return dict(H=1.,W=np.ones(1),x=x[None],xs=-one,xt=0*one,G=g[None],B=B[None],w=w[None],m=((g-B)/x)[None],am=g[0]/B[0]-1,mu=(1-B/g).max())
def drift(f,nt,ne,k,M):
    from full import S
    z=np.load(SH+'/../'+f); h,P,W=z['h'],float(z['P']),z['W']; s=S(nt,ne,k,.04,W=W,X1=1.04); assert abs(s.x-z['x']).max()<1e-12; y,sg=radau(M); x=1-sg; E=s.ev(x); th,G,B=s.fields(h); one=np.ones((nt,M)); ph=h-th; f=lambda q:q@E.T; a=G@s.eC-1
    xi=s.xi.copy(); t=th*xi; mm=(G-B)*xi; t[:,0]=(th@s.D.T)[:,0]; mm[:,0]=((G-B)@s.D.T)[:,0]
    return dict(H=P,W=W,x=x*one,xs=-one,xt=0*one,G=f(G),B=f(B),w=f(t),m=f(mm),am=(a*W).mean(),mu=(1-B/G)[:,s.x<=1].max())
def period(o,kind,l,steps):
    if len(o.b['W'])==1: return sl.expm(o.A(o.at(0.),kind,l))
    Y=halfmap(o,kind,l,steps)
    if kind=='polar': Y[:o.M]*=-1                            # undo the sign of the half-period map
    return Y
if __name__=='__main__':
    bg,Ms,steps=sys.argv[1],[int(q) for q in sys.argv[2].split(',')],int(sys.argv[3]); ks=eval('['+(sys.argv[5] if len(sys.argv)>5 else '2,3')+']'); p=bg.split(':'); O=[]
    for M in Ms: b=css(float(p[1]),M) if p[0]=='css' else drift(p[1],*map(int,p[2:5]),M); O.append(Bg(b,M))
    print(bg,'P %.5f <a> %.5f max mu %.4f'%(O[-1].H,O[-1].b['am'],O[-1].b['mu']),flush=True)
    for kd in sys.argv[4].split(','):
        kind,l=kd.split(':'); l=int(l); S=[]; lab=[]
        for o in O:
            Y=period(o,kind,l,steps); M=o.M; ms=[int(.4*M),int(.5*M),int(.6*M)]
            for k in ks:
                Cm,b=compress(o,Y,l,k,max(ms))
                for m in ms: j=np.concatenate([np.arange(m)+i*max(ms) for i in range(b)]); w=np.linalg.eigvals(Cm[np.ix_(j,j)]); w=w[(w.imag>-1e-12)&(abs(w)>1e-6)]; S.append(w[np.argsort(-abs(w))]); lab.append((M,k,m))
        r=[[(float(np.log(abs(z))/o.H),float(abs(np.angle(z))/np.pi)) for z in s[:4]] for s in S]; md=[np.median([q[i][0] for q in r]) for i in range(3)]; sp=[np.ptp([q[i][0] for q in r]) for i in range(3)]
        print('  ',kind,l,' | '.join('%+.4f (phase %.3f, spread %.0e)'%(md[i],r[-1][i][1],sp[i]) for i in range(3)),flush=True)
        open(SH+'/other.jsonl','a').write(json.dumps(dict(bg=bg,P=O[-1].H,am=float(O[-1].b['am']),mu=float(O[-1].b['mu']),kind=kind,l=l,med=md,spread=sp,all=r,settings=lab))+'\n')
