"""(a) causal type of the curves phi_u=0 and A=0; (b) conservation of the symplectic form; (c) partner of the growing mode from the left eigenvector."""
from common import *
def cc(M): # Clenshaw-Curtis weights on [0,1] nodes of Ops
    o=Ops(M); return (o.J@np.eye(M))[-1]
for tag in TAGS:
    B,S=bgrun(tag,128,Tend=8.)
    print('==',tag)
    # curves: ds along curve; ingoing ray speed -gb/2, outgoing = u const. Tangent (du,dr): dv ~ dr+gb/2 du. spacelike if du*dv<0
    pts={'phi_u':[],'A':[]}
    for s in S:
        T=-np.log(B.us-s[0])
        if not 4<T<7.9: continue
        o=B.o; f=bgf(o,s[2],s[1]); y=np.linspace(2e-3,1.3,1500)*float(B.rc(T))/s[1]
        for k,q in (('phi_u',f[2]),('A',f[3])):
            v=o.ev(q,y); i=np.where(v[1:]*v[:-1]<0)[0]
            for j in i: a=y[j]-v[j]*(y[j+1]-y[j])/(v[j+1]-v[j]); pts[k].append((s[0],a*s[1],float(o.ev(f[5],a)[0]),T,a*s[1]/float(B.rc(T))))
    for k in pts:
        P=np.array(pts[k]); out=[]
        for i in range(len(P)):
            c=P[(P[:,3]>P[i,3])&(P[:,3]<P[i,3]+.05)]
            if len(c)==0: continue
            c=c[np.argmin(abs(c[:,1]-P[i,1]))]
            if abs(c[4]-P[i,4])<.15: du=c[0]-P[i,0]; out.append((P[i,3],P[i,4],((c[1]-P[i,1])/du)/(P[i,2]/2)))
        out=np.array(out); I=out[(out[:,1]<1)]; print(k,'(dr/du)/(gb/2) along the curve inside the cone [below -1: spacelike; above -1: timelike]: min %.3f max %.3f'%(I[:,2].min(),I[:,2].max()))
        sel=I[::max(1,len(I)//14)]; print('   T, r/rc, slope:',[tuple(np.round(q,2)) for q in sel])
    for M in (64,96):
        w=cc(M)
        # (b)
        for Ta,Tb in (((4.42,5.25) if tag==TAGS[0] else (4.05,4.8)),(5.45,5.9)):
            C,h,R,u,t=state(B,S,Ta,M); o=C.o; D=np.stack([np.cos(3*o.x)+o.x**2,np.exp(-((o.x-.4)/.2)**2)],1)
            out=march(C,h,R,u,Tb,D=D,store=1,trim=False)[1]; Om=[];F=[];X=[];Z=[]
            for s in out:
                r=o.x*s[1]; f,n=pert(o,s[2],s[1],s[3]); b=bgf(o,s[2],s[1]); psi=r[:,None]*f; e=b[2]/b[4]
                Om.append(s[1]*w@(psi[:,0]*s[3][:,1]-psi[:,1]*s[3][:,0])); F.append((f[-1,0]*n[-1,1]-f[-1,1]*n[-1,0])/e[-1]); A=b[3][-1]; X.append(f[-1]-n[-1]/(s[1]**2*A)); Z.append((s[1]*A/e[-1])**2)
            X=np.array(X);Z=np.array(Z);Xm=(X[1:]+X[:-1])/2;dX=np.diff(X,axis=0); fl=-np.cumsum((Z[1:]+Z[:-1])/2*(Xm[:,0]*dX[:,1]-Xm[:,1]*dX[:,0]))
            Om=np.array(Om);F=np.array(F); lhs=(Om-F)[1:]-(Om-F)[0]; print('M',M,'window %.2f-%.2f'%(Ta,Tb),'Omega start %.4e end %.4e | change of Omega-[f,n]/e %.6e, minus integral of Z[X,dX] %.6e, max rel. diff %.1e; opposite sign control %.1e'%(Om[0],Om[-1],lhs[-1],fl[-1],abs(lhs-fl).max()/abs(lhs).max(),abs(lhs+fl).max()/abs(lhs).max()),flush=True)
        # (c)
        for T0 in (4.,4.6,5.2):
            P,C,h,R,u,t=hmap(B,S,T0,M); o=C.o; x=o.x; ev,Ve=np.linalg.eig(P); ul,Vl=np.linalg.eig(P.T); j=np.argmax(ev.real); g=Ve[:,j].real; wg=ev[j].real
            l=Vl[:,np.argmax(ul.real)].real/w; l=l/abs(l).max()      # density of the left vector = psi of the partner
            ii=slice(1,-1); c=np.linalg.lstsq(np.polynomial.chebyshev.chebvander(2*o.x-1,30)*np.sqrt(w)[:,None],l*np.sqrt(w),rcond=None)[0]; ch=np.polynomial.chebyshev.Chebyshev(c); h2=2*ch.deriv()(2*o.x-1)
            out=P@h2; q=slice(2,-6); jt=np.argmin(abs(ev-np.exp(HE))); tr=Ve[:,jt].real; G=np.stack([h2,tr,g],1)[q]; co=np.linalg.lstsq(G,out[q],rcond=None)[0]; mult=co[0]; res=np.linalg.norm(out[q]-G@co)/np.linalg.norm(mult*h2[q]); rnd=np.linalg.norm(h2[q]-G[:,1:]@np.linalg.lstsq(G[:,1:],h2[q],rcond=None)[0])/np.linalg.norm(h2[q])
            x=o.x; b=(x>.7)&(x<.97); sl=np.polyfit(np.log(1-x[b]),np.log(abs(l[b])),1)[0]
            ex=[]
            for wt in (np.exp(HE),-1.):
                k=np.argmin(abs(ul-wt)); q2=Vl[:,k].real/w; q2/=abs(q2[(x>.2)&(x<.9)]).max(); b2=(x>.8)&(x<.995); y1=np.log(1-x[b2]); a1=np.polyfit(y1,q2[b2],1); r1=np.std(q2[b2]-np.polyval(a1,y1))/np.std(q2[b2]); ex.append((np.round(ul[k],3),'slope against log(1-x) %.3f, unexplained part %.2f, value at .8 %.3f'%(a1[0],r1,np.interp(.8,x,q2))))
            print('   left vectors of translation and of the shift near the cone:',ex)
            print('M',M,'T %.2f'%t,'w growing %.3f, partner predicted e^{2HE}/w=%.4f measured %.4f, residual after removal of translation and growing mode %.1e (part of h2 not along these two %.2f) | l at 0, 1: %.1e %.1e | exponent at the cone %.2f'%(wg,np.exp(2*HE)/wg,mult,res,rnd,l[0],l[-1],sl),flush=True)
        if M==64:
            z=ev[np.argsort(-abs(ev))][:12]; print('  leading rates:',np.round(np.log(abs(z))/HE,3)); print('  products w_i w_j / e^{2HE} closest to 1:',np.round(sorted([abs(a*b/np.exp(2*HE)-1) for i,a in enumerate(z) for b in z[i:]])[:4],3))
