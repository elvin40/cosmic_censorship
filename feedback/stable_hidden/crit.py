"""Critical exterior at the switch: periodic orbit, its multipliers, position of the first marginal sphere r*/r_C on outgoing cones."""
from fsys import *
from scipy.integrate import solve_ivp
def flow(y,g0,g1,al,lam=1.,tol=1e-12):
    # y=(e,P,s,log r): ds/dF=A/p, dlog r=ds/(1+w), p=sqrt(eA+P^2), w=P/p
    def f(g,y):
        A=1-2*al*lam*np.cos(g)**2-al*y[0]; p=np.sqrt(max(y[0]*A+y[1]**2,1e-300)); return [2*(y[1]+lam*np.sin(2*g)),lam*y[1]*np.sin(2*g)/y[0]-1+2*al*lam*np.cos(g)**2+2*al*y[0],A/p,A/p/(1+y[1]/p)]
    return solve_ivp(f,[g0,g1],y,rtol=tol,atol=tol*1e-2,method='DOP853',dense_output=True)
def periodic(al,lam,y0,tol=1e-12):
    y=np.array(y0)
    M=lambda z:flow([z[0],z[1],0,0],0,np.pi,al,lam,tol).y[:2,-1]
    for _ in range(30):
        h=1e-6; J=np.array([(M(y+h*e)-M(y-h*e))/(2*h) for e in np.eye(2)]).T; d=np.linalg.solve(J-np.eye(2),y-M(y)); y=y+d
        if abs(d).max()<1e-11: break
    q=flow([*y,0,0],0,np.pi,al,lam,tol); g=np.linspace(0,np.pi,2001); Y=q.sol(g); A=1-2*al*lam*np.cos(g)**2-al*Y[0]
    return y,np.linalg.eigvals(J),q.y[2,-1],q.y[3,-1],A.min(),A.max(),abs(M(y)-y).max()
if __name__=='__main__':
    for al,lam in ((0.068841309190,1.),(.0719,1.),(.15,.6919084)):
        for tol in (1e-10,1e-12):
            ps=P0star(al,lam,tol); q=ext(ps,al,lam,tol)[1]
            # state after k*pi closest to a fixed point of the g -> g+pi map
            S=[np.array([np.interp(k*np.pi,q.t,q.y[j]) for j in (0,1)]) for k in range(1,int(q.t[-1]/np.pi)+1)]; i=np.argmin([abs(S[j+1]-S[j]).sum() for j in range(len(S)-1)]); 
            y,mu,Ds,Dr,a,b,r=periodic(al,lam,S[i],tol); L=np.log(abs(mu).max()); print('al',al,'lam',lam,'tol',tol,'P0*',ps,'crossings',len(S),'fixed pt',y,'multipliers',mu,'period in s',Ds,'log r per period',Dr,'2m/r range',1-b,1-a,'power of r*: ',Dr/L,'res',r,flush=True)
    for tol in (1e-10,1e-12):
        for al in (.45,.3,.2,.15,.1,.08,.072,.07,.069,.06885,.068842):
            P0=P0int(al,tol) if al<.3 else P0int(al,tol)
            y0=[2*P0*1e-6,P0,0,0]
            f=flow([2*P0*1e-6+2*(1+al)*1e-12,P0,0,0],1e-6,1e-5,al,1.,tol)
            # integrate to A=0 in F
            def rhs(g,y):
                A=1-2*al*np.cos(g)**2-al*y[0]; p=np.sqrt(max(y[0]*A+y[1]**2,1e-300)); return [2*(y[1]+np.sin(2*g)),y[1]*np.sin(2*g)/y[0]-1+2*al*np.cos(g)**2+2*al*y[0],A/p,A/p/(1+y[1]/p)]
            ev=lambda g,y:1-2*al*np.cos(g)**2-al*y[0]; ev.terminal=True
            q=solve_ivp(rhs,[1e-6,60],[2*P0*1e-6+2*(1+al)*1e-12,P0,0,0],rtol=tol,atol=tol*1e-2,method='DOP853',events=ev); print('al',al,'tol',tol,'P0',round(P0,8),'F*-pi/2',q.t[-1],'s*',q.y[2,-1],'r*/r_C',np.exp(q.y[3,-1]),flush=True)
