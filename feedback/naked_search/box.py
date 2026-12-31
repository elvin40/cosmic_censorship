"""Two-parameter box refinement. Around the deepest cell the box is refined by a factor 6 in both parameters, 7 times (12x12 cells each). Recorded: largest depth, class counts, fraction of cells within 1 of the largest depth, and the smallest range over a cell row.
A codimension-one threshold: largest depth grows by about gamma*log 6 = 0.67 per level and deep cells stay on a curve. An open visible set: beyond some level all cells of the box are deep and undecided. usage: box.py name"""
import sys,os,json,time;D_=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D_)
import numpy as np
from dn import *
import dn
from families import P
B=dict(twobump=(lambda v,x,y:x*(P(v,.6,.3)+y*P(v,2.4,.5)),(.3,3),(-2.,2.)),
 threebump=(lambda v,x,y:1.0*P(v,.4,.2)+x*P(v,1.2,.25)+y*P(v,2.6,.4),(-2.,2.),(-2.,2.)),
 cascade=(lambda v,x,y:x*P(v,.25,.085)+y*P(v,2.,.35),(1.3,1.6),(-1.5,1.5)),
 rotating=(lambda v,x,y:x*(P(v,.8,.45)+.2*np.exp(-(v/2)**2))*np.stack([np.cos(y*v),np.sin(y*v)]),(.2,2.5),(0.,8.)),
 chargewidth=(lambda v,x,y:np.stack([x*P(v,.7,.4),y*v*P(v,1.2,.5)]),(-2.,2.),(-2.,2.)))
def run_(name,rule,N=801,n=12,L=8):
    f,(x0,x1),(y0,y1)=B[name];rg=np.random.default_rng(len(name));out=[]
    for l in range(L):
        X=np.linspace(x0,x1,n);Y=np.linspace(y0,y1,n);M=np.full((n,n),-9.);K=np.zeros((n,n),int)
        for i in range(n):
            for j in range(n): o=depth(lambda v:f(v,X[i],Y[j]),N=N if l<3 else 2*N-1);M[i,j]=o['D'] if np.isfinite(o['D']) else -9;K[i,j]=o['cls']
        # deepest cell away from the smooth inner maximum; rule 'edge': the cell next to a class change with the largest depth
        Z=M.copy();E=np.zeros((n,n),bool)
        E[:-1]|=K[:-1]!=K[1:];E[1:]|=K[:-1]!=K[1:];E[:,:-1]|=K[:,:-1]!=K[:,1:];E[:,1:]|=K[:,:-1]!=K[:,1:]
        if rule=='edge' and E.any(): Z[~E]=-99
        i,j=np.unravel_index(np.argmax(Z),Z.shape);out.append(dict(level=l,x=float(X[i]),y=float(Y[j]),dx=float(X[1]-X[0]),dy=float(Y[1]-Y[0]),Dmax=float(Z.max()),Dmed=float(np.median(M)),near=float((M>Z.max()-1).mean()),cls=[int((K==c).sum()) for c in range(4)],edge=float(E.mean())))
        w=(x1-x0)/6,(y1-y0)/6;x0,x1,y0,y1=X[i]-w[0]/2,X[i]+w[0]/2,Y[j]-w[1]/2,Y[j]+w[1]/2
    return out
if __name__=='__main__':
    for name in (sys.argv[1:] or B):
        for rule in('max','edge'):
            t=time.time();o=run_(name,rule);open(D_+'/box.jsonl','a').write(json.dumps(dict(name=name,rule=rule,levels=o,t=time.time()-t))+'\n')
            print(name,rule,round(time.time()-t));[print('  ',q) for q in o]
