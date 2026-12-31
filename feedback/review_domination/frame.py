"""Check of (4.1) of DOMINATION: psi+beta V from its script against the mode that scale.py finds directly at fixed (u,r). Needs the files *_v.npz that scale.py writes (not stored)."""
import sys; sys.dont_write_bytecode=True; import numpy as np; sys.path.insert(0,'../domination'); import order
for nm in ('s1_48x64','s2B','s3B','s4C','s5B','d32B'):
    r=dict(np.load('../domination/data/%s.npz'%nm)); r['mu']=r['w'][0].real if 'w' in r else r['mu']; o=order.ana(r); z=np.load(nm+'_v.npz'); n=o['n']; h,A,x,D=r['hs'],r['A'],r['x'],r['Dx']; xi=np.r_[0,1/x[1:]]; th=h-h@A.T; g=np.exp(((th*th*xi)@A.T)*x); gb=g@A.T; gC=gb[:,-1:]; V=((gb/gC-x)+x)*(h@D.T)+((g-gb)/gC)*th*xi
    s=np.sign(np.trapezoid(order.ana(r)['m'][:,-1]*np.sign(1),o['ts'])); tau=r['d']-r['d']@A.T; s=1 if abs(((((2*th*tau*xi)@A.T)*x)-((g*((2*th*tau*xi)@A.T)*x)@A.T)/gb)[:,-1]-o['m'][:,-1]).max()<1e-9 else -1
    e=[]
    for i,v in zip(z['idx'],z['v']):
        j=i/(int(z['idx'][-1]))*n; 
        if abs(j-round(j))>1e-9: continue
        j=int(round(j)); w=s*r['d'][j]+o['beta'][j]*V[j]; w=np.interp(z['y'],x,w-w[0]); w/=abs(w).max(); w=w-w[0]; e.append(min(abs(w-v).max(),abs(w+v).max()))
    print(nm,'phases compared',len(e),'max sup-difference %.1e, median %.1e'%(max(e),np.median(e)))
