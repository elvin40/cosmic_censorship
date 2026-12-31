"""Radius of convergence in the amplitude at a threshold amplitude (s=1 is the threshold of the discrete scheme) of K(y,y;1+z), against the distance V-y to the first singular ray V.
Coefficients c_n of z^n, n<M. R = radius from a fit of log|n c_n| on n>=M/2; pole = nearest pole(s) of the [m/m] Pade approximant of dK/dz. usage: near.py line N"""
import numpy as np,sys,ser,ev_lines as EL,dn
M=31
def pade_poles(c):
    m=(len(c)-1)//2;c=c[:2*m+1];s=np.abs(c[-1]/c[2])**(1/(len(c)-3));c=c/s**np.arange(len(c));A=np.array([[c[m+i-j] for j in range(1,m+1)] for i in range(1,m+1)]);q=np.linalg.lstsq(A,-c[m+1:2*m+1],rcond=1e-9)[0]
    r=np.roots(np.r_[1,q][::-1]);num=np.array([sum(c[k-j]*(1 if j==0 else q[j-1]) for j in range(k+1)) for k in range(m+1)]);res=np.polyval(num[::-1],r)/np.polyval(np.polyder(np.r_[1,q][::-1]),r)
    o=np.argsort(abs(r));return [(r[i]/s,res[i]/s) for i in o if abs(res[i])>1e-3*np.abs(res).max()][:4]
if __name__=='__main__':
    k,N=sys.argv[1],int(sys.argv[2]);R,f=EL.L()[k];v=np.linspace(0,R,801);c=None
    for it in range(4):
        h=f(v+1e-300);t=EL.thr(v,h,1e-15);z=dn.run(v,h*t);c=v[np.nanargmax(z[2])];print("V %.7f code %d Kmax %.2f"%(c,z[0],np.nanmax(z[2])));v=dn.grid(R,N,c,10.**-(2+.5*it),.75) if it<3 else v
    h=h*t;top=int(np.searchsorted(v,c))+1;d=c-v;out={};n=np.arange(1,M)
    want=[int(np.searchsorted(-d,-x)) for x in .7*10**(-np.arange(0,40)/12.)]
    for sc in (1.,1e-3,1e-6,1e-9,1e-12):
        H=np.zeros((top+1,M));H[:,0]=h[:top+1];H[:,1]=h[:top+1]*sc;C,_=ser.run(v[:top+1],H,False,top)
        for i in want:
            a=C[i][1:]
            if i in out or i>top or not np.all(np.isfinite(a)) or np.any(a==0): continue
            b=np.polyfit(n[M//2-1:],np.log(np.abs(a*n))[M//2-1:],1)[0]
            if -14<b<14: out[i]=(d[i],np.exp(-b)*sc,a,sc,C[i,0])
    P=[]
    for i in sorted(out):
        x,r,a,sc,K0=out[i];p=pade_poles(a*n);P.append((x,r));print('V-y %.3e K %.3f R %.3e R/(V-y)^4.355 %.3g | sign of c_n '%(x,K0,r,r/x**4.355)+''.join('+' if q>0 else '-' for q in a)+' | poles of dK/dz over R: '+' '.join('%.2f%+.2fi(%.2f)'%((q*sc/r).real,(q*sc/r).imag,w.real/1) for q,w in p),flush=True)
    P=np.array(P);g=(P[:,0]<.3)&(P[:,1]>3e-14);print('slope of log R against log(V-y), V-y<.3, R>3e-14: %.3f'%np.polyfit(np.log(P[g,0]),np.log(P[g,1]),1)[0]);np.savez('out/near_%s_%d.npz'%(k,N),P=P)
