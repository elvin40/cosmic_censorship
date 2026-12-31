"""growth of small changes of a, and of b with a retuned, in the evolution near the end point: phi_c difference at equal T. rate from the envelope over one half period"""
from field4 import *
f,out,c,N=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]); d=min((q for q in map(json.loads,open(out)) if q['N']==N),key=lambda d:abs(d['c']-c)); F_=Fam2(f,N); th=F_.sched(d['lo']['b'],d['c'],4.5); b=d['lo']['b']; q=F_.tune(b,d['c'],d['lo']['a'],1e-9); a=q['a']; up=(d['lo']['us']+d['hi']['us'])/2; off=F_.T0+np.log(F_.us)
def hist(a,b): H=run(F_.r,F_.h(a,b,d['c']),NS,.9,True,1.,th)[3]; m=np.r_[True,np.diff(H[:,0])>0]&(H[:,0]<up); T=-np.log(up-H[m,0])+off; return CubicSpline(T,H[m,1]),T[-1]
S0,_=hist(a,b); Ts=np.arange(10.6,19,.01)
for nm,da,db in (('a',1e-13,0),('a',1e-15,0),('b',0,1e-9),('b',0,1e-11),('b',0,1e-12)):
    aa=a+da if db==0 else F_.tune(b+db,d['c'],a,1e-9)['a']; S,_=hist(aa,b+db); D=S(Ts)-S0(Ts); out_=[]
    for w0 in np.arange(10.6,15.4,.6):
        i=(Ts>=w0)&(Ts<w0+1.9); j=(Ts>=w0+1.9)&(Ts<w0+3.8); A=D[(Ts>=w0)&(Ts<w0+.6)]; B=D[(Ts>=w0+3.845)&(Ts<w0+4.445)]; r=(A@B)/(A@A) if len(A)==len(B) else np.nan; out_.append('%.1f: |d| %.0e mult %.3g rate %.3f'%(w0,abs(A).max(),r,np.log(abs(r))/3.845))
    print(nm,da,db,*out_,sep='\n   ')
