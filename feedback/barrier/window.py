"""Area growth over windows in the energy int gamma Theta^2 dx (q=1): (1/2H) sum over the K windows of a half period of log(s1 s2) of the window maps. K=0: instantaneous form (two.py). Data: cubic B-splines, spacing D."""
from two import *
def job(q):
    nm,d,Dl=q; b=make(nm,10.,d); x,e,xi=b.x,b.e,b.G.xi; T=x[:,None]*b.E1; V=basis(xi,Dl,8.); I=np.abs(b.C[-1]*e); a=b.amean(); nt=int(np.ceil(b.H/(.8*d))/8+1)*8; dt=b.H/nt; r=rates(b.map(.8*min(a/(1-a),1),(1.,))[0],b.H,2)[0].real; res=[]
    Ls=[b.L(b.t0+k*dt/2) for k in range(2*nt+1)]; Gq=[np.sqrt(I*b.co(b.t0+k*dt)['gam'])[:,None]*T for k in range(nt+1)]
    for K in (8,4,2,1):
        s=0; m=nt//K
        for w in range(K):
            Y=V
            for k in range(w*m,(w+1)*m): A,B,C=Ls[2*k:2*k+3]; k1=A@Y;k2=B@(Y+dt/2*k1);k3=B@(Y+dt/2*k2);k4=C@(Y+dt*k3);Y=Y+dt/6*(k1+2*k2+2*k3+k4)
            R=np.linalg.qr(Gq[w*m]@V)[1]; sv=np.linalg.svd(np.linalg.solve(R.T,(Gq[(w+1)*m]@Y).T),compute_uv=False); s+=np.log(sv[0]*sv[1])/2/b.H
        res.append(s)
    z=np.log(sv[:3])/b.H; return '%-13s d=%.3f D=%.2f <a>=%.3f rates %.3f %.3f | half area rate, 8,4,2,1 windows per half period: %s | log s1,s2,s3 per H (one window) %s'%(nm,d,Dl,a,r[0],r[1],np.round(res,3),np.round(z,3))
if __name__=='__main__':
    with Pool(5) as p:
        for r in p.imap(job,[(n,d,D) for n in ['path %g'%s for s in (.4,.6,.8,.9,.95,1.)]+['rough 8','rough 11','rough 16','rough 20','rough 22','rough 35','long 3 1.8 0','long 4 1.8 0','css 0.3333333333','css 0.57613','css 0.69688'] for d,D in ((.04,.2),(.02,.2),(.02,.1))],1): print(r,flush=True)
