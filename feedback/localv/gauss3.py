from gauss import *
import json
def best5(x,al,Bm,it=500):
    def P(z): c=np.exp(-1-4*sg(z[3]));A=c*np.exp(-3-3*sg(z[4]));return dict(x=x,B=Bm*sg(z[0]),s=.15+.5*sg(z[1]),db=z[2]*10,eps=A*np.exp(-al/x**2),A=A,c=c)
    r=minimize(lambda z:first_(P(z)),[2.,-1.5,-al/14,-.5,1.],method='Nelder-Mead',options=dict(maxiter=it));return r.fun,P(r.x)
def report(p,Ns=(601,1201)):
    for N in Ns:
        v,vp,Ar,E,C,ok=evolve(p,N);w,S=fields(Ar[:,0],vp);rel,G,Gn=quant(w,S,v);k=np.unravel_index(np.nanargmin(rel),rel.shape)
        print('  N',N,'arrive',ok,'max|c| %.1e'%np.nanmax(C[:,8]),'max mu %.3f'%np.nanmax(C[:,4]),'min rel %.5f'%np.nanmin(rel),'at y/eps %.2g'%(v[2*k[0]]/p['eps']),'v %.3g'%v[k[1]],'min G %.4f'%np.nanmin(G),'min Gn %.5f'%np.nanmin(Gn),flush=True)
if __name__=='__main__':
    for x,al,Bm in ((.9,40,1.15),(.9,40,1.),(.9,100,1.15),(.9,100,1.)):
        f,p=best5(x,al,Bm);print('first cone rel %.5f'%f,json.dumps({k:float('%.6g'%t) for k,t in p.items()}),flush=True)
        if f<0: report(p)
