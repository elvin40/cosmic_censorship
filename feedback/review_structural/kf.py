"""Claim 2: rerun of the author's k-family test (his run(), other grids), plus overlap of the amplitude axis with the change of k, and with the growing mode."""
import os,sys; H=os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode=True; sys.path.insert(0,H+'/../structural_cone')
import kfam; from kfam import *
for k2,X in ((.01,600),(.05,160),(.1,120),(.3,60)): run(k2,.05,.35,X)
run(.05,.02,.2,200); run(.3,.025,.25,50)
for k2,X in ((.01,600),(.05,200),(.1,120),(.2,80),(.3,60)):
    G=Grid(X,.05); w=lambda q:G.D@bg(q,G)[0]; e=.01*k2; a=w(k2); b=(w(k2+e)-w(k2-e))/(2*e); W=omega(G.x)*.05*(G.xi<X-4); ip=lambda f,g:(W*f*g).sum(); print('k2 %.2f cosine(axis, change of k) %.4f'%(k2,ip(a,b)/np.sqrt(ip(a,a)*ip(b,b))))
