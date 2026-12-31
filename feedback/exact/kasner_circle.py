"""Past cone of the vertex for every Kasner triple p1<0<p2<=p3 (u>=1). Coefficients of the non-smooth terms at the axes, exact (Beta functions), and numerical exponent check.
Near axis e_j, tangent direction k with p_k>p_j or p_k<p_j: E(c)=int_0^1 s^{-p_j}(1+c^2 s^{2(p_j-p_k)})^{1/2}ds. Non-smooth in c only if p_k>p_j."""
import mpmath as mp
mp.mp.dps=30
def P(u): q=1+u+u*u; return -u/q,(1+u)/q,u*(1+u)/q
def case(pj,pk):
    # x_k = dE/dc = a c + b c^g + ..., g=(1-pk)/(pk-pj); b=int_0^inf regularised = Beta
    D=pk-pj; g=(1-pk)/D
    # int_0^inf s^{pj-2pk}(1+s^{-2D})^{-1/2} ds (analytic continuation), w=s^{-2D}
    z=(2*pk-pj-1)/(2*D)  # int = 1/(2D) int w^{z-1}(1+w)^{-1/2} dw = B(z,1/2-z)/(2D)
    b=mp.gamma(z)*mp.gamma(mp.mpf(1)/2-z)/mp.gamma(mp.mpf(1)/2)/(2*D); a=1/(1+pj-2*pk)
    r=(1-pj)/(1-pk); ex=r if r>2 else r/(r-1) if r<2 else 2
    return r,ex,a,b
def num(pj,pk):
    f=lambda c:mp.quad(lambda s:c*s**(pj-2*pk)/mp.sqrt(1+c*c*s**(2*(pj-pk))),[0,c**(1/(pk-pj))/10,c**(1/(pk-pj)),min(10*c**(1/(pk-pj)),mp.mpf(1)/2),1]); r,ex,a,b=case(pj,pk); g=(1-pk)/(pk-pj)
    return [mp.nstr((f(c)-a*c)/c**g/b,8) for c in (mp.mpf(10)**-3,mp.mpf(10)**-5)]
for u in [1,1.2,mp.sqrt(2),1.5,2,1+mp.sqrt(2),3,5,20]:
    p1,p2,p3=P(mp.mpf(u)); s=f"u={mp.nstr(u,5)} p=({mp.nstr(p1,4)},{mp.nstr(p2,4)},{mp.nstr(p3,4)})"
    ex=[]
    for nm,pj,pk in (('axis2/x3',p2,p3),('axis1/x3',p1,p3),('axis1/x2',p1,p2)):
        if abs(pk-pj)<1e-9: s+=f" {nm}: none"; continue
        r=(1-pj)/(1-pk)
        if abs(r-2)<1e-9: s+=f" {nm}: x^2 log x"; ex.append(2); continue
        r,e,a,b=case(pj,pk); ex.append(e); s+=f" {nm}: weight ratio {mp.nstr(r,5)} exponent {mp.nstr(e,5)} b={mp.nstr(b,4)} num/pred {num(pj,pk)}"
    print(s,' min exponent',mp.nstr(min(ex),5),flush=True)
