"""finite amplitude, D=4: at all labels, f=w/sigma. X=f f''/f'^2 (log-convexity: X>=1; convexity: X>=0), and M=[kappa/(e^K-1)-2]/(2w) ((E): M>=0), L: d2 log w/dlog s^2 / ... data of opt.py with free outer amplitude and free eps
jet in s: w(s+d)=a0+a1 d+a2 d^2; with u=log sigma: g=log(w/sigma); X=1+(g_uu-g_u)/g_u^2"""
import sys,json,time;from opt import *
def dat2(z,LR,N,b,LV,wd=.25):
    V=np.exp(LR+LV);R=1.6*V;v,vp=grid2(R,N,1.);nd=np.linspace(0,LR,len(z));zz=np.asarray(z)
    def p(v):
        r=np.sqrt(1+v*v);return np.interp(np.log(r),nd,zz)/r*np.exp(-(v/np.exp(LR))**4)+b/V*np.exp(-((v/V-1)/wd)**2)
    X,W=leggauss(8);X=(X+1)/2;W=W/2;dv=np.diff(v);phi=np.concatenate([[0],np.cumsum((p(v[:-1,None]+dv[:,None]*X)*W).sum(1)*dv)]);return v,vp,phi+v*p(v)
def fields(v,vp,h,s):
    H=np.zeros((3,len(v)));H[0]=s*h;H[1]=h;A,E,C,T,last,n=go(v,vp,H,store=1);w=-A[:,0]/vp;w0,w1,w2=w[:,0],w[:,1],w[:,2]
    with np.errstate(all='ignore'):
        lw1=s*w1/w0;lw2=s*lw1/s+s*s*(2*w2/w0-(w1/w0)**2)      # d/dlog s, d2/dlog s^2 of log w
        gu=(lw1-2)/2;guu=lw2/4;X=1+(guu-gu)/gu**2;Mg=gu/w0*(1);return w0,gu,guu,X,Mg,last,n,C
GU=0.
def rep(z,LR,N,b,LV,s,hn=None):
    v,vp,h=dat2(z,LR,N,b,LV);w0,gu,guu,X,Mg,last,n,C=fields(v,vp,h,s);H=w0.shape[0];y=v[::2][:H,None];i=np.arange(0,N,2)[:,None]
    ok=(np.arange(N)[None]>=i+max(8,N//20))&(np.arange(N)[None]<n)&(y>.02)&(i<=last)&(w0>0)&~(np.abs(gu)<GU)
    def mn(q,ok=ok):
        a=np.where(ok&np.isfinite(q),q,99);k=np.unravel_index(a.argmin(),a.shape);return float(a[k]),float(y[k[0],0]),float(v[k[1]])
    return dict(s=s,last=int(last),n=int(n),N=N,wmax=float(np.nanmax(np.where(ok,w0,0))),X=mn(X),gu=mn(gu),M=mn(Mg),L=mn(guu),cerr=float(np.nanmax(C[:,8])))
if __name__=='__main__':
    r=min((json.loads(l) for l in open('opt.jsonl')),key=lambda r:r['chk'][1][0]);z=r['z'];LR=r['LR']
    for b,LV in ((.05,3.),(.02,6.)):
        for s in (.1,.2,.3,.4,.5,.6,.7,.8,.9,1.,1.2):
            for N in (481,961):
                q=rep(z,LR,N,b,LV,s);print(b,LV,{k:(tuple('%.5g'%a for a in x) if isinstance(x,tuple) else x if isinstance(x,int) else round(x,6)) for k,x in q.items()},flush=True)
