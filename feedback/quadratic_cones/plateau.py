"""(1) kernel k~=(x/w)k on the plateau, from the code of positive_split (read only): value against 3 and against 8w/x-5. (2) rough data: int over H of sup_x j, compared with log(mu-)/2. (3) top of A against 1+6/(3-a1)."""
from cone import *; import importlib.util
sp=importlib.util.spec_from_file_location('ker',F+'/positive_split/ker.py'); sys.modules['ker']=ker=importlib.util.module_from_spec(sp); sp.loader.exec_module(ker)
b=Bg('5'); q=ker.Quad(b.o); r=[]
for i in range(0,b.n,10):
    s=i/b.n; k,f=q.kern(b.at(np.array([s]))[0]); a,th=f['a'],f['th']; z=(abs(a-1)<.03)&(abs(abs(th)-1)<.03)&(abs(b.x*f['hx']-th)<.03); j=np.where(z)[0]
    if len(j)<8 or np.log(b.x[j[-1]]/b.x[j[0]])<1.5: continue
    x1=b.x[j[-1]]; w=q.w; zz=(w>b.x[j[0]])&(w<x1); r.append((s,np.log(x1/b.x[j[0]]),k[j[-1]-1][zz].min(),k[j[-1]-1][zz].max(),8*b.x[j[0]]/x1-5))
print('solution 5: phases with a plateau of log-length > 1.5:',len(r)); [print('  phase %.2f log-length %.2f  k~ at its outer end, w on the plateau: min %.2f max %.2f | 8w/x-5 at the inner end: %.2f'%v) for v in r[::3]]
for nm,W in (('1f',0),('2',0),('3',0),('4',0),('5',0),('32',0),('6',0),('7',0)):
    b=Bg(nm); q4=(2,-2,1,1,0.); J=[]
    for i in range(0,b.n,2):
        f=b.f(i/b.n); w,wt,wx=weight(b,f,q4); z=w>0; B,a,Wd=(f[k][1:] for k in ('B','a','W')); j=1.5*a*Wd-.5+.5*(wt-(B-b.x[1:])*wx); J.append(j[z].max())
    print(nm,'mean over time of sup_x j: %.2f, max %.2f'%(np.mean(J),max(J)),flush=True)
b=Bg('5')
for a1 in (1.,0.,-1.,-2.,-3.): P,_=prep(b,'amp',(2,a1,1,1,0.),n=20); print('a1',a1,'top of A over the 5 phases before the front (phase 0..0.2): %.2f..%.2f'%(min(P[i][0][-1] for i in range(5)),max(P[i][0][-1] for i in range(5))),'plateau value %.2f'%(1+6/(3-a1)),'max over the half period %.2f'%max(p[0][-1] for p in P),flush=True)
