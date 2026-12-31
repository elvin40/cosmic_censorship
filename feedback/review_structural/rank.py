"""Claims 6,7. Mass-response part P-P0 in several norms modulo translation; the same split for the other two terms of the equation; the scalar inequality with the rank-one part taken from P itself (no reference to the mass response)."""
from rs import *
from numpy.linalg import norm,svd
NORMS={'(1-x)omega f_x^2':W,'f_x^2':1+0*YQ,'(1-x) f_x^2':1-YQ,'x^2 f_x^2':YQ**2,'(1-x)^2 omega f_x^2':(1-YQ)**2*OM}
def coords(o,P,h0,h1,deg,w):                    # square matrix in coordinates of the image space spanned by start space (author's compression) and full image
    a,l,Y,X,e=setup(o,P,h0,h1,deg,w); return a,X.T@Y,e@X,norm(Y-X@(X.T@Y))
def S(A,D):                                     # A=map, D=part whose leading singular part is split off
    U,s,Vt=svd(D); u,m,sg=U[:,0],Vt[0],s[0]; R=A-sg*np.outer(u,m); mu=m@u; p=svd(R,compute_uv=False)[0]; p1=norm(R.T@m); d=(sg*mu-p)
    ok=d>0; q=d*d/(4*p1*sg)*(1 if ok else -1); K=(d-np.sqrt(d*d-4*p1*sg))/(2*p1) if q>1 else np.nan; return u,s,mu,p,p1,q,(np.log(sg*mu-p1*K)/HE if q>1 else np.nan)
def l2coords(o,P,h0,h1,deg):                    # plain L2 of dh modulo constants and translation
    V=np.polynomial.legendre.legvander(2*o.x-1,deg)[:,1:]; Ev=np.sqrt(WQ)[:,None]*o.ev(np.eye(o.N),YQ); one=np.sqrt(WQ)[:,None]
    def pr(h): Q,_=np.linalg.qr(np.c_[one,Ev@hu_(o,h)]); return lambda F:F-Q@(Q.T@F)
    q0=Ev@hu_(o,h0); q0-=one[:,0]*(one[:,0]@q0); V=V-np.outer(hu_(o,h0),q0@(Ev@V)/(q0@q0)); U,s,Vt=svd(pr(h0)(Ev@V),full_matrices=False); k=s>1e-6*s[0]; X=U[:,k]; Y=pr(h1)(Ev@(P@V)@Vt[k].T/s[k]); a=X.T@pr(h0)(Ev@h0); e=X.T@pr(h1)(Ev@h1); return a/norm(a),X.T@Y,e/norm(e),0.
if __name__=='__main__':
    B,St=bgrun(TAGS[0],128,Tend=7.8)
    for T in (4.17,4.51,4.85,5.19,5.53):
        for M,d in ((64,24),(96,48)) if T in (4.17,5.19) else ((64,24),):
            maps={e:hmap(B,St,T,M,eps=e)[0] for e in ((1,1,1),(1,1,0),(1,0,1),(0,1,1))}; _,h0,_,_,Tb=state(B,St,T,M); o=Ops(M); h1=-state(B,St,Tb+HE,M)[1]; print('T %.2f M %d deg %d'%(Tb,M,d))
            for n in (*NORMS,'L2 of dh'):
                f=(lambda P:l2coords(o,P,h0,h1,d)) if n[0]=='L' else (lambda P:coords(o,P,h0,h1,d,NORMS[n])); a,A,e,lost=f(maps[1,1,1]); r=[]
                w,X=np.linalg.eig(A); i=np.argmax(abs(w)); v=np.real(X[:,i]); v/=norm(v); wl,XL=np.linalg.eig(A.T); L=np.real(XL[:,np.argmax(abs(wl))]); L/=norm(L)
                A0=f(maps[1,1,0])[1]; u,s,mu,p,p1,q,rt=S(A,A-A0); u2,s2,mu2,pp,pp1,q2,rt2=S(A,A)
                print('  %-22s mass part sv %.0f %.1f %.1f, |P0| %.1f, second sv of P %.1f, cos(u,axis) %.2f cos(u,mode) %.2f cos(axis,mode) %.2f cos(axis,left) %.2f | mu %.2f p %.1f p1 %.1f ratio %.2f rate %.2f | split of P itself: ratio %.2f rate %.2f'%(n,*s[:3],norm(A0,2),s2[1],abs(u@e),abs(u@v),abs(e@v),abs(a@L),mu,p,p1,q,rt,q2,rt2),flush=True)
                if n[0]=='(' and 'x)omega' in n and M==64: print('     other terms removed: scattering part sv',np.round(svd(A-f(maps[1,0,1])[1],compute_uv=False)[:3],1),' ray part sv',np.round(svd(A-f(maps[0,1,1])[1],compute_uv=False)[:3],1))
    print('self-similar, map over H: split of the map itself against split of the mass part')
    for k2 in KS[:5]:
        o,h,Lm,_=css(k2,64); kk,aa,K0=lin(o,h,np.eye(64),(1,1,0)); L0=K0/(-aa)
        for t in (1,2,3,4): A=coords(o,sl.expm(Lm*HE*t),h,h,24,W)[1]; A0=coords(o,sl.expm(L0*HE*t),h,h,24,W)[1]; print('  k2 %.4f %dH ratio mass split %.2f, own split %.2f'%(k2,t,S(A,A-A0)[5],S(A,A)[5]))
