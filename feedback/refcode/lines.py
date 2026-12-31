"""Data lines name -> (R, f, ex) used in the rechecks. ex = exponent of the core width in 1-s/s*. Profiles are those of the checked documents (formulas imported or copied, evolution is ref)."""
import os,sys,importlib.util
H=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H,H+'/../pairing',H+'/../scan',H+'/../review_scan']
from ref import *
from crit import thr,cray,arrive
from scipy.interpolate import CubicSpline as CS
import ev_lines as EL
G=lambda v,c,w:np.exp(-((v-c)/w)**2)
z2,z3=np.load(H+'/../convex_proof_2/echo.npz'),np.load(H+'/../review_four/echo3.npz')
def ec(z,t): C=CS(z['x'],z['h'][t]);a,b=float(C(1.)),float(C(1.,1));return lambda r:np.where(r<=1,C(np.minimum(r,1.)),a+b*(r-1)*np.exp(-2*(r-1)**2))
mx=EL.G(np.linspace(0,1,2001)[1:],.05,.02).max();E2,E3=.118,.075
B={'one pulse':(4.5,lambda v:v*G(v,1.2,.35)),'two opposite':(5.,lambda v:G(v,1.,.3)-.7*G(v,2.,.25)),'packet':(5.,lambda v:np.sin(6*v)*G(v,1.5,.6)),'far shells':(5.,lambda v:G(v,.5,.12)+.9*G(v,2.5,.12)),'core+weak far':(4.,lambda v:G(v,.4,.15)+.15*G(v,2.3,.4)),
 'high freq':(5.,lambda v:np.sin(25*v)*G(v,1.5,.5)),'steps':(4.5,lambda v:np.tanh(40*(v-1))*G(v,1.2,.5)),'ker':(3.,lambda r:1.5*EL.G(r,.05,.02)/mx+(1-2*r)*np.exp(-(r/2.2)**8)),'echo2':(2.,ec(z2,0),E2),'echo2b':(2.,ec(z2,4),E2),'echo3':(2.,ec(z3,0),E3),'echo3b':(2.,ec(z3,3),E3),'echo3c':(2.,ec(z3,6),E3)}
def fam(b,c,x):                                    # review_four/c_E.py fun, minus its value at 0
    g=lambda a,w:np.exp(-((x-a)/w)**2)
    if b[:2] in('e2','e3'):
        z=z2 if b[1]=='2' else z3;C=CS(z['x'],z['h'][int(b[2])]);y=x/.6;e=np.where(y<=1,C(np.minimum(y,1.)),float(C(1.))+float(C(1.,1))*(y-1)*np.exp(-2*(y-1)**2));yy=np.linspace(0,1/.6,20001);n=np.ptp(np.where(yy<=1,C(np.minimum(yy,1.)),float(C(1.))+float(C(1.,1))*(yy-1)*np.exp(-2*(yy-1)**2)))
        return e/n+sum(a*np.cos(np.pi*k*x) for k,a in enumerate(c[:6],1))*.3+sum(a*g(q,.07) for a,q in zip(c[6:],(.65,.75,.85,.95)))*.5
    if b=='two': return sum(a*g(q,w) for a,(q,w) in zip(c,((.3,.1),(.45,.12),(.6,.15),(1.,.2),(1.4,.2),(1.8,.2),(2.1,.2),(2.4,.2),(2.6,.15),(2.85,.12))))
    return sum(a*np.cos(np.pi*k*x) for k,a in enumerate(c,1))
def chains():
    o={}
    for p in sorted(os.listdir(H+'/chains')):
        b=p.split('_')[0];c=np.load(H+'/chains/'+p);o['chain_'+p[:-4]]=(3. if b=='two' else 1.,lambda x,b=b,c=c:fam(b,c,x)-fam(b,c,np.zeros(1))[0],E2 if b[:2]=='e2' else E3 if b[:2]=='e3' else .23)
    return o
def refs():
    s=importlib.util.spec_from_file_location('refcma',H+'/../review_scan/cma.py');w=os.getcwd();os.chdir(H+'/../review_scan');m=importlib.util.module_from_spec(s);s.loader.exec_module(m);os.chdir(w);o={}
    for p in sorted(os.listdir(H+'/../review_scan/best')):
        b=p.split('_')[0]
        if ('_E_' in p or p.startswith('log1_M')) and b!='rough': o['ref_'+p[:-4]]=(dict(cos=1.,ker=4.,far=8.,two=6.,log=2.,log1=1.)[b],lambda v,b=b,x=np.load(H+'/../review_scan/best/'+p):x@m.basis(b,v),.23)
    return o
def lab():
    return {'lab_'+k:q[:2] for k,q in EL.L().items()}
def base(n,l,N):
    """starting grid; the log data are clustered at 1"""
    return clus(l[0],N,1.,1e-5,.7) if n[:7]=='ref_log' else lin(l[0],N)
