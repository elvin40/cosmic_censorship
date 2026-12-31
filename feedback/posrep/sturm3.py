"""Central field: zeros of d phi_c/dV and s d_s |d phi_c/dV|: near-center limit of s dA/ds."""
from taylor import *
from scipy.interpolate import CubicSpline as CS
for nm,sgn in (('sin 12v',0),('cos 4pi v',0),('two pulses, opposite',0)):
    gr,f=data()[nm];S=None
    for N in (801,1601):
        v,vp=gr(N);h=f(v)-f(v)[0];S=S or thr(v,vp,h);o=[]
        for fr in (.3,.9):
            P=[]
            for t in (-1e-3,1e-3):
                C=go(v,vp,S*fr*(1+t)*h)[2];p=CS(v[::2],C[:,1]);z=p.derivative().roots(extrapolate=False);P.append((p,z[(z>.05)&(z<.97)]))
            z0,z1=P[0][1],P[1][1];o.append([(round(float(a),4),float('%.3g'%((b-a)/2e-3))) for a,b in zip(z0,z1)] if len(z0)==len(z1) else 'n/a')
        print(nm,N,'(zero V0, s dV0/ds) at .3:',o[0],' at .9:',o[1],flush=True)
