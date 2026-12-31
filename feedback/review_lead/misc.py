import os,sys; sys.dont_write_bytecode=True; D=os.path.dirname(os.path.abspath(__file__)); os.chdir(D+'/w'); sys.path[:0]=['.',D+'/ex']
from ev4 import *; import json; from scipy.interpolate import CubicSpline; C=np.polynomial.chebyshev
z=np.load('../sec48.npz'); x,h,H=z['x'],z['h'],float(z['H']); n=len(h)
# FD residual
F=np.r_[h,-h]; k=np.fft.fftfreq(2*n,1/(2*n)); k[n]=0; ht=np.real(np.fft.ifft((1j*np.pi*k/H)[:,None]*np.fft.fft(F,axis=0),axis=0))[:n]; an=lambda f:CubicSpline(x,f,axis=1).antiderivative()(x); d=lambda f:np.where(x>0,f/np.maximum(x,1e-9),0)
ph=d(an(h));ph[:,0]=h[:,0];hx=CubicSpline(x,h,axis=1)(x,1);b=d(h-ph);b[:,0]=hx[:,0]/2;g=np.exp(an(x*b*b));gb=d(an(g));gb[:,0]=1;g1=gb[:,-1:];R=ht-(gb/g1-x)*hx-(g-gb)*b/g1; print('BVP profile, finite-difference residual rms at x=.01,.1,.3,.6,1:',['%.1e'%np.sqrt(np.mean(R[:,np.argmin(abs(x-q))]**2)) for q in (.01,.1,.3,.6,1.)],'rms h_t %.2f'%np.sqrt(np.mean(ht**2)))
m=x>.75;y=2*(1-x[m])/.25-1; e=1.95
for deg in (4,8,12,16,20):
    V=C.chebvander(y,deg); r=h[:,m].T-V@np.linalg.lstsq(V,h[:,m].T,rcond=None)[0]; w=(1-x[m])**e; s=w-V@np.linalg.lstsq(V,w,rcond=None)[0]; print('polynomial degree %d on .75<x<1: rms residual of h %.1e, of (1-x)^1.95 %.1e'%(deg,np.sqrt(np.mean(r**2)),np.sqrt(np.mean(s**2))),'-> bound on the coefficient %.1e'%(np.sqrt(np.mean(r**2))/np.sqrt(np.mean(s**2))))
# cut threshold
r=np.arange(1,2401)/2400.; A0=1.5494448527
for wd in (.15,.4):
    dat=lambda A:A*np.exp(-((r-1)/wd)**2); f=lambda A:run(r,dat(A),NS,.98,False)[0]; A=.3
    while f(A)!=1: A*=1.03
    lo,hi=bis(f,A/1.03,A,1e-12)
    for q in (1e-3,1e-5,1e-7):
        o=run(r,dat(lo*(1-q)),NS,.98,True); Hh=o[3]; ok=Hh[:,4]<2400-40; i=np.argmax(np.where(ok,Hh[:,2],0)); print('data h=A exp(-((r-1)/%.2f)^2) cut at r=1: A* %.8f, 1-A/A* %.0e: max mu (more than 40 rays left) %.3f at ray count left %d, r %.4f; phi_c extrema values %s'%(wd,lo,q,Hh[i,2],2400-Hh[i,4],Hh[i,3],[round(float(Hh[j,1]),2) for j in extrema(Hh[ok,0],Hh[ok,1])][:6]))
# location of large jumps in the direction grid
R={tuple(np.round(json.loads(l)['c'],6)):json.loads(l) for l in open('../../examples/data/thrmap5.jsonl')}
def g_(i,j):
    if i*i+j*j>66: return None
    return R.get(tuple(np.round(pt(i,j),6)))
print('grid edges with |du*|>.35 (i,j)->(i\',j\') du*, u* values')
for i in range(-8,9):
    for j in range(-8,9):
        for a,b in ((1,0),(0,1)):
            p,q=g_(i,j),g_(i+a,j+b)
            if p and q and p.get('us') and q.get('us') and abs(p['us']-q['us'])>.35: print((i,j),(i+a,j+b),round(q['us']-p['us'],2),end='; ')
print()
