"""g_j family: vacuum check and the twist mode h_{x phi}=S^{2a}(v^j-u^j)^2 (linearized Ricci), numerical differentiation-free (sympy, 40 digits). a>0: control.
Also Kasner with scalar: rate -2p1; hypergeometric coefficient that excludes echoes."""
import sympy as sp, mpmath as mp
u,v,x,f,e,A=sp.symbols('u v x f e A',positive=True); X=(u,v,x,f)
def lin(j,a,wrong=False):
    S=u**j+v**j; W=v**(2*j)-u**(2*j); g=sp.zeros(4)
    g[2,2]=S**(2*A); g[3,3]=S**(-2*A)*W**2; g[0,1]=g[1,0]=-sp.Rational(j*j)*sp.Integer(2)**sp.Rational(2,j)*S**(2*A**2-2*A)/2
    H=S**(2*A)*(v**j-u**j)**2*((v+u) if wrong else 1); h=sp.zeros(4); h[2,3]=h[3,2]=H
    gi=g.inv().applyfunc(sp.simplify); hi=-gi*h*gi
    def Ga(M,k): return None
    G0=[[[sum(gi[i,l]*(g[l,b].diff(X[c])+g[l,c].diff(X[b])-g[b,c].diff(X[l])) for l in range(4))/2 for c in range(4)] for b in range(4)] for i in range(4)]
    G1=[[[sum(gi[i,l]*(h[l,b].diff(X[c])+h[l,c].diff(X[b])-h[b,c].diff(X[l]))+hi[i,l]*(g[l,b].diff(X[c])+g[l,c].diff(X[b])-g[b,c].diff(X[l])) for l in range(4))/2 for c in range(4)] for b in range(4)] for i in range(4)]
    sub={u:sp.Rational(3,10),v:sp.Rational(13,10)}; out=[]
    N_=lambda z:abs(sp.N(z.subs(A,a).subs(sub),40))
    r0=r1=0
    for b in range(4):
        for c in range(b,4):
            R0=sum(G0[i][b][c].diff(X[i])-G0[i][b][i].diff(X[c]) for i in range(4))+sum(G0[i][i][l]*G0[l][b][c]-G0[i][c][l]*G0[l][b][i] for i in range(4) for l in range(4))
            R1=sum(G1[i][b][c].diff(X[i])-G1[i][b][i].diff(X[c]) for i in range(4))+sum(G1[i][i][l]*G0[l][b][c]+G0[i][i][l]*G1[l][b][c]-G1[i][c][l]*G0[l][b][i]-G0[i][c][l]*G1[l][b][i] for i in range(4) for l in range(4))
            r0=max(r0,N_(sp.sympify(R0))); r1=max(r1,N_(sp.sympify(R1)))
    return r0,r1
for j in (1,2,3):
    a=-sp.sqrt(2-sp.Rational(1,j)); r=lin(j,a); w=lin(j,a,True)[1]
    c=(2-2*a)/(2-a); print('j',j,'Ricci %.1e linearized %.1e | wrong mode %.2e | c=%.6f rate 2c-2=%.6f'%(r[0],r[1],w,c,2*c-2),flush=True)
j=2; a=sp.sqrt(sp.Rational(3,2)); r=lin(j,a); c=(2-2*a)/(2-a); print('a>0, j=2: Ricci %.1e, c=%.6f (<0: x expands, no compact section)'%(r[0],c))
for w in (.5,1.8237,5): print('echo frequency',w,'|coefficient of (1-z)^(1/2+iw)| = %.4f'%abs(mp.gamma(mp.mpc(-.5,-w))/(mp.gamma(mp.mpc(0,-w/2))*mp.gamma(mp.mpc(.5,-w/2)))))
t,r,p1=sp.symbols('t r p1',positive=True); p2=(1-p1)/2; V=t**(-4*p2)
print('Kasner (p1,p2,p2), v=t^(-4p2): (t r^5 t^(4p2) v_t)_t =',sp.simplify(sp.diff(t*t**(4*p2)*sp.diff(V,t),t)),' kappa=4p2-2 =',sp.simplify(4*p2-2),' vacuum:',(4*p2-2).subs(p1,-sp.Rational(1,3)),' (7,1,1)/9:',(4*p2-2).subs(p1,sp.Rational(7,9)))
