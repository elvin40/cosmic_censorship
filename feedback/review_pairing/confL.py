"""Refutation test of conjecture (L) of PAIRING 6.3: dK[F(h)] for F nondecreasing (smooth step, tanh) at the exact echoing profile 2 (phase chosen by seed 13) x s/s*. dn.py and red.py, central differences, several N; and other phases."""
from mid import *
sys.path[:0]=[FB+'review_scan',FB+'redshift'];import dn,red
def Kc(nm,v,h):
    if nm=='dn': a=dn.run(v,h,.9995);return a[2][-1]
    e=(v[-1]-v[-2])*np.arange(1,13);return red.q(np.r_[v[1:],1+e],np.r_[h[1:],h[-1]+(h[-1]-h[-2])*np.arange(1,13)])[6][len(v)-2]
if __name__=='__main__':
    g=np.random.default_rng(13);f=g.choice(FM);x=float(g.choice([.5,.9,.99,.9999]));P=rnd(np.random.default_rng(14),lin(2000),f);print(f,x)
    H=CS(lin(2000),P);H=(lambda H:lambda v:H(v))(H)
    v=lin(300);h=H(v);lev=np.sort(h)[::-1][int(.286*301)];print('level',lev,'h range',h.min(),h.max(),'h at 0',h[0],'h at 1',h[-1]);print('h>level on',[(float(a),float(b)) for a,b in zip(v[1:][np.diff((h>lev)*1)==1],v[1:][np.diff((h>lev)*1)==-1])],h[::25].round(3))
    for xx in (.9999,.999,.99):
        for w in (.02,.1):
            for nm,Ns in (('dn',(400,800,1600)),('red',(800,1600))):
                o=[]
                for N in Ns:
                    v=lin(N);h=H(v);s=thr(v,h,1e-11)*xx;F=.5*(1+np.tanh((h-lev)/(w*np.ptp(h))));e=min(1e-3,.05*(1-xx));t=1e-2;q=(Kc(nm,v,s*(h+e*F))-Kc(nm,v,s*(h-e*F)))/2/e/s;q0=(Kc(nm,v,t*(h+.1*F))-Kc(nm,v,t*(h-.1*F)))/.2/t/t;o.append('%.5g (K2: %.5g, ratio %.4g)'%(q,q0,q/q0/s))
                print('s/s* %g width %g'%(xx,w),nm,' | '.join(o),flush=True)
