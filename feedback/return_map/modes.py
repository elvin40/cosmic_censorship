"""Return map of echoing solutions in the label frame: t=-log r_C on the fixed past cone v=V, x=r/r_C, state h on [0,1] modulo constants.
usage: modes.py NAME RES STEPS.   NAME s1 s2 s3 s51, RES a|b (two background grids).
Writes NAME_RES.json: budget on C, right/left eigenvectors along one basic time H, identities (I1),(I2),(I3), amplitude gains, compressions."""
import os,sys; os.environ.setdefault('OMP_NUM_THREADS','4'); sys.dont_write_bytecode=True
import numpy as np, json, resource, time
from scipy.linalg import expm; from scipy.interpolate import make_interp_spline as mis
D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../third',D+'/../ladder',D+'/../r1_cert']
class Geo:
    """rhs with Jacobian, and fields (th,G,B) normalized by B(1)=1; complex arguments allowed"""
def background(nm,res):
    """grid object with rhs(h,jac), fields(h); H, sign sg, drift c0, spline hf"""
    if nm=='s1':
        import dss; nt,nx={'a':(48,64),'b':(40,48)}[res]; p=dss.Prob(nt,nx); u=np.load(D+'/../r1_cert/sol_s1_%d_%d.npz'%(nt,nx))['u']; H=.5/u[p.n]; h=u[:p.n].reshape(nt,nx); t=np.arange(nt)/nt*H; o=p.o
        s=Geo(); s.x=o.x; s.nx=nx; s.eC=np.eye(nx)[-1]; s.rhs=lambda h,jac=False:dss.rhs(o,h,jac); s.D=o.D; s.A=o.Am; s.ev=o.ev
        def F(h): b,g,gb=dss.geo(o,h); return h-h@o.Am.T,g/gb[:,-1:],gb/gb[:,-1:]
        s.fields=F; sg,c0=-1.,0.
    else:
        import full
        if nm in('s2','s3'): s,h,H=full.load(D+'/../ladder/'+{'s2a':'s2r','s2b':'s2a','s3a':'s3a','s3b':'s3'}[nm+res]+'.npz'); sg,c0=-1.,0.; t=s.t(H)
        else:
            z=np.load(D+'/../index/sol/last_s51_81.npz' if res=='a' else D+'/s51_b.npz'); s=full.S(len(z['h']),int(z['ne']),int(z['k']),.04,W=z['W'],X1=1.04); assert abs(s.x-z['x']).max()<1e-12
            H=float(z['P']); c0=float(z['kap'])*H; t=s.t(H); h=z['h']+float(z['kap'])*t[:,None]; sg=1.
    hf=mis(np.r_[t-H,t,t+H,2*H],np.vstack([sg*(h-c0),h,sg*h+c0,h[:1]+(1+(sg>0))*c0 if sg>0 else h[:1]]),k=9,axis=0); return s,H,sg,c0,hf
def cone(s,h):
    """a, theta, phi on C"""
    th,G,B=s.fields(h); return G@s.eC-1,th@s.eC,(h-th)@s.eC
if __name__=='__main__':
    nm,res,m=sys.argv[1],sys.argv[2],int(sys.argv[3]); T0=time.time(); s,H,sg,c0,hf=background(nm,res); nx=s.nx; dh=hf.derivative(); x=s.x; out=dict(name=nm,res=res,steps=m,H=H,nx=nx)
    ts=np.arange(m+1)/m*H; dt=H/m; hs=hf(ts); r3=np.sqrt(3)/6; E=[]; M=np.eye(nx)
    out['residual']=float(max(abs(dh(q)[None]-s.rhs(hf(q)[None])).max() for q in ts[::max(1,m//20)]))
    for i in range(m):
        L=s.rhs(hf(ts[i]+np.array([.5-r3,.5+r3])*dt),True)[1]; e=expm(dt/2*(L[0]+L[1])+np.sqrt(3)/12*dt*dt*(L[1]@L[0]-L[0]@L[1])); E.append(e); M=e@M
    S=sg*M; w,V=np.linalg.eig(S); o=np.argsort(-abs(w)); w,V=w[o],V[:,o]; U=np.linalg.inv(V)            # rows of U: left eigenvectors
    rates=np.log(abs(w))/H; real=abs(w.imag)<1e-8*abs(w); mean=lambda f:np.trapezoid(f,ts)/H
    a,th,ph=cone(s,hs); kap=mean(a); f_t=lambda f:mis(ts,f,k=7).derivative()(ts); ze=-f_t(ph); out.update(kappa=kap,mean_zeta2=mean(ze**2),rates=[[float(r),float(np.angle(z)/np.pi)] for r,z in zip(rates[:10],w)])
    mu=a/(1+a); out['budget']=dict(mass_in=[float(mu.min()/2),float(mu.max()/2)],passed_per_basic_time=float(np.exp(-H)),radiated=float(1-np.exp(-H)),flux_check=float(np.trapezoid(np.exp(-ts)*.5*(1-mu)*ze**2,ts)/(mu[0]/2)),loss_per_log=float(mean(ze**2/a)))
    print(nm,res,'H %.5f kappa %.5f <zeta^2> %.5f residual %.1e'%(H,kap,out['mean_zeta2'],out['residual']),'rates',np.round(rates[:8],4),flush=True); print('  budget',out['budget'],flush=True)
    # amplitude defect  Def = d/ds N(s h)-N(h) at s=1, split: ray speed (focusing) and source
    ep=1e-30; hc=hs*(1+1j*ep); thc,Gc,Bc=s.fields(hc); N=s.rhs(hs); xi=np.r_[0,1/x[1:]]
    up=(Bc.real-x)>=0; hx=np.where(up,hs@s.D.T,hs@getattr(s,'DL',s.D).T); dF=Bc.imag/ep*hx; dS=(Gc-Bc).imag/ep*(hs-hs@s.A.T)*xi; Def=dF+dS
    chk=np.array([s.rhs(hs[i:i+1],True)[1][0]@hs[i]-N[i] for i in range(0,m,m//8)]); out['defect_check']=float(abs(chk-Def[:m:m//8]).max()/abs(Def).max())
    # modes along the period
    def track(k):
        d=[np.real(V[:,k])]; l=[None]*(m+1); l[m]=np.real(U[k]); lam=rates[k]
        for i in range(m): d.append(E[i]@d[-1]*np.exp(-lam*dt))
        l[m]=l[m]*1.; 
        for i in range(m-1,-1,-1): l[i]=l[i+1]@E[i]*np.exp(-lam*dt)
        return np.array(d),np.array(l),lam
    out['modes']=[]; ngrow=[k for k in range(12) if real[k] and w[k].real>0 and rates[k]>.02]; TR={}
    def dcone(d):
        z=hs+1j*ep*d; th_,G,B=s.fields(z); da=(G@s.eC).imag/ep; dph=((z-th_)@s.eC).imag/ep; return da,dph
    h1=hs-hs[:,:1]; ref=lambda d:np.sqrt((((d-d@s.A.T)[:,x<=1])**2*np.gradient(x[x<=1])).sum(1))                  # L2 norm of delta theta on [0,1]
    for k in ngrow:
        d,l,lam=track(k); TR[k]=(d,l); da,dph=dcone(d); q=da/(1+a); dze=-(f_t(dph)+lam*dph); I2=(mean((1+a)*q*q)-mean(2*ze*dze*q))/mean(q*q)
        nz=int((q[1:]*q[:-1]<0).sum()); logm=float(mean(2*ze*dze/q)) if nz==0 else None
        A=(l*hs).sum(1); sgn=np.sign(mean(A)); A=A*sgn; Bf=(l*dF).sum(1)*sgn; Bs=(l*dS).sum(1)*sgn; B=Bf+Bs; nA=abs(mean(A)); c=(l*h1).sum(1)[:,None]*d/(l*d).sum(1)[:,None]
        r=dict(rate=lam,I2_rate=float(I2),q_zeros=nz,marginal_loss=logm,one_plus_kappa_minus_loss=None if logm is None else 1+kap-logm,I1_ratio=float(mean(B)/mean(A)),A_minmax=[float(A.min()/nA),float(A.max()/nA)],B_minmax=[float(B.min()/nA),float(B.max()/nA)],focus=float(mean(Bf)/mean(A)),source=float(mean(Bs)/mean(A)),
               share_of_amplitude_dir=[float(v) for v in np.percentile(ref(c)/ref(h1),[0,50,100])],cos=[float(v) for v in np.percentile([abs(((u_-u_@s.A.T)[x<=1]*(v_-v_@s.A.T)[x<=1]*np.gradient(x[x<=1])).sum()) for u_,v_ in zip(h1/ref(h1)[:,None],d/ref(d)[:,None])],[0,50,100])])
        out['modes'].append(r); print('  mode',{a_:(np.round(b,4).tolist() if b is not None else None) for a_,b in r.items()},flush=True)
    # amplitude gains over n basic times from several phases: E=mu_C e^{-t}/2
    G=[]
    for j in range(0,m,m//8):
        P=np.eye(nx)
        for i in range(m): P=E[(j+i)%m]@P if j+i<m else E[(j+i)%m]@P       # E is H-periodic (Jacobian is even in h)
        d=hs[j].copy(); g=[]
        for n in range(4):
            z=hs[j]+1j*ep*d; mu_=1-1/s.fields(z[None])[1][0]@s.eC if False else None; Gz=(s.fields(z[None])[1][0]@s.eC); g.append(float((Gz.imag/ep)/(Gz.real*(Gz.real-1)))); d=sg*(P@d)   # d log mu_C
        G.append([ts[j]/H]+[g[0]]+[g[i+1]/g[i] for i in range(3)])
    out['amplitude_gain']=G; print('  phase, dlogE/ds, gain 1,2,3 (relative) ; e^{lambda H}=%.4g, coordinate %.4g'%(w[0].real,np.exp((1-kap)*H))); [print('   ',' '.join('%.4g'%v for v in g)) for g in G]
    # compression of the map to span{amplitude}, {amplitude, v-shift, time shift}
    kv=min(ngrow,key=lambda k:abs(rates[k]-(1-kap))); C=[]
    for j in range(0,m,m//8):
        P=np.eye(nx)
        for i in range(m): P=E[(j+i)%m]@P
        P=sg*P; R=lambda d:((d-s.A@d)*np.sqrt(abs(np.gradient(x))))[x<=1]; ray=[]
        for B_ in ([h1[j]],[h1[j],TR[kv][0][j]],[h1[j],TR[kv][0][j],dh(ts[j])]):
            Q=np.array(B_).T; q=np.linalg.lstsq(np.array([R(v) for v in Q.T]).T,np.array([R(P@v) for v in Q.T]).T,rcond=None)[0]; e=np.linalg.eigvals(q); ray.append(float(e[np.argmax(abs(e))].real))
        C.append(ray)
    out['compression']=C; print('  leading eigenvalue of the compression to 1,2,3 directions, by phase:'); print(np.array2string(np.array(C),precision=4))
    json.dump(out,open(D+'/%s_%s_%d.json'%(nm,res,m),'w'),indent=1); np.savez(D+'/top_%s_%s.npz'%(nm,res),ts=ts,x=x,d=TR[ngrow[0]][0],l=TR[ngrow[0]][1],h=hs)
    print('rss MB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>>20,'%.0fs'%(time.time()-T0))
