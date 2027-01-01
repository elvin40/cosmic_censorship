"""Relative error of the formulas against the flow solutions. error = sin(angle) = smallest relative error over multiples. Direct solutions in L^2(w)/V_x, functionals in the dual space L^2(1/w) on ker V_x.
w: I = explicit power weight, F = formula weight of chain.py, II = flow weight. R: v (from h_x) and the periodic leading mode; L: b. Formulas: Bessel (Dirichlet core, QUADRATIC_JOIN), local (exact frozen core), uniform (with the distance to the end).
defect: angle between the image of the formula under the exact flow over one step and the formula at the next node, per unit of intrinsic time; gap = relaxation rate of the Airy problem. b is replaced by its density on 60 splines (nodal values are noisy). usage: compare.py names"""
from pa_forms import *; from chain import fw; from moving import wE,Aof,plateauL
def err(a,c): a=a/np.linalg.norm(a); c=c/np.linalg.norm(c); return np.sqrt(max(0,1-(a@c)**2))
if __name__=='__main__':
    Lc=Loc()
    for nm in sys.argv[1:]:
        h=Hp(nm,K); F=Forms(h,Lc); s=F.s; b=h.b; vp,Bp,lg=periodic(h); A0=2; AA=[]
        for k in range(K+1): A0=max(A0,min(Aof(h.F[k]),8)) if k else 2; AA.append(A0)
        print('%s H %.3f leading rate %.4f intrinsic length %.3f H, Airy time T %.2f'%(nm,b.H,lg/b.H,s.S[-1]/b.H,F.T[-1]))
        for frac in (.05,.1,.15,.2,.3,.4,.5,.6,.7,.8,.9,1.):
            k=s.k0+int(np.argmin(abs(s.S/s.S[-1]-frac))); o=F.at(k); f=h.F[k]; db=dens(b,f,h.B[k]); e=[]
            for w in (wE(b,f,AA[k]),fw(b,f,o,AA[k]),weight_e(b,f,'rv',h.B[k],dict(v=h.v[k]))):
                fr=Fw(b,f,w); r=fr.r; pv=lambda q:fr.pr(r*q); pb=lambda d:fr.pr(np.where(r>0,b.Q*d/np.where(r>0,r,1),0)); pB=lambda d:pb(dens(b,f,d)); lB=plateauL(b,f)*f['th']
                e.append([err(pv(h.v[k]),pv(plateau(b,f)*f['th'])),err(pv(h.v[k]),pv(o['R1'])),err(pv(vp[k]),pv(o['R1'])),err(pB(h.B[k]),pb(lB)),err(pB(h.B[k]),pb(o['L1'])),err(pB(h.B[k]),pb(o['L2']))])
            d=''
            if k+2<=s.k1:
                o2=F.at(k+2); f2=h.F[k+2]; S=h.S[k+1]@h.S[k]; ds=s.S[o2['i']]-s.S[o['i']]; w1,w2=fw(b,f,o,0),fw(b,f2,o2,0); a,c=Fw(b,f,w1),Fw(b,f2,w2); inv=lambda G,d:G.pr(np.where(G.r>0,d/np.where(G.r>0,G.r,1),0)); d='| defect R %.3f L %.3f gap %.3f'%(err(c.pr(c.r*(S@o['R1'])),c.pr(c.r*o2['R1']))/ds,err(inv(a,b.Q*dens(b,f,S.T@(b.Q*o2['L2']))),inv(a,b.Q*o['L2']))/ds,F.gap[o['i']])
            print(' frac %.2f tau %+6.2f A %.1f'%(frac,h.tau[k],AA[k])+''.join(' | %s R: Bessel %.3f local %.3f periodic %.3f; L: Bessel %.3f local %.3f uniform %.3f'%((q,)+tuple(x)) for q,x in zip(('I','F','II'),e))+' '+d,flush=True)
