"""Referee check. Kerr, ingoing PG frame. (1) inversion of (f,fb,lam) from two null vectors; (2) [KS] formulas for
omb', eta', trch', omega' with the displayed Err terms: residual O(s^3) for (f,fb) -> s(f,fb); (3) response to a perturbation of size d."""
from mpmath import mp, mpf, matrix, sin, cos, sqrt, exp
mp.dps = 40; h = mpf(10)**-13; a, m = mpf('0.8'), mpf(1)
def g(x):
    v, r, t, p = x; S = r*r+a*a*cos(t)**2; s2 = sin(t)**2; D = r*r+a*a-2*m*r; G = matrix(4, 4)
    G[0,0] = -(1-2*m*r/S); G[0,1] = G[1,0] = 1; G[0,3] = G[3,0] = -2*m*r*a*s2/S; G[1,3] = G[3,1] = -a*s2
    G[2,2] = S; G[3,3] = ((r*r+a*a)**2-D*a*a*s2)*s2/S; return G
def frame(x):
    v, r, t, p = x; S = r*r+a*a*cos(t)**2; D = r*r+a*a-2*m*r; q = sqrt(S)
    return [[0,-1,0,0], [2*(r*r+a*a)/S, D/S, 0, 2*a/S], [0,0,1/q,0], [a*sin(t)/q, 0, 0, 1/(q*sin(t))]]  # e3,e4,e1,e2
def F(x, s, d):
    v, r, t, p = x
    f = [s*(sin(t)*mpf('.7')+d*cos(v+p)*sin(r)), s*(mpf('.4')*cos(t)*r/2+d*sin(v-r))]
    fb = [s*(mpf('.6')*sin(t)*cos(t)-d*cos(r+p)), s*(mpf('.5')*sin(t)*r/3+d*sin(p+t))]
    return f, fb, exp(mpf('.3')*cos(t)*r/2+d*sin(v+t))
dot = lambda u, w: sum(i*j for i, j in zip(u, w))
def newframe(x, s, d):
    e3, e4, e1, e2 = frame(x); f, fb, l = F(x, s, d); ff, bb, fbf = dot(f,f), dot(fb,fb), dot(f,fb); e = [e1, e2]
    E4 = [l*(e4[i]+f[0]*e1[i]+f[1]*e2[i]+ff/4*e3[i]) for i in range(4)]
    Ea = [[e[k][i]+fb[k]/2*(f[0]*e1[i]+f[1]*e2[i])+fb[k]/2*e4[i]+(f[k]/2+ff*fb[k]/8)*e3[i] for i in range(4)] for k in (0,1)]
    E3 = [((1+fbf/2+ff*bb/16)*e3[i]+(fb[0]+bb*f[0]/4)*e1[i]+(fb[1]+bb*f[1]/4)*e2[i]+bb/4*e4[i])/l for i in range(4)]
    return [E3, E4]+Ea
ip = lambda G, X, Y: sum(G[i,j]*X[i]*Y[j] for i in range(4) for j in range(4))
def conn(fr, x):   # C[A][B][C] = g(D_A e_B, e_C)
    E = fr(x); G = g(x); dE = []
    for k in range(4):
        p, q = list(x), list(x); p[k] += h; q[k] -= h; P, Q = fr(p), fr(q)
        dE.append([[(P[A][i]-Q[A][i])/(2*h) for i in range(4)] for A in range(4)])
    N = matrix(4,4); M = [[ip(G,E[A],E[B]) for B in range(4)] for A in range(4)]
    c = [[[0]*4 for _ in range(4)] for _ in range(4)]
    for A in range(4):
        for B in range(4):
            br = [sum(E[A][k]*dE[k][B][i]-E[B][k]*dE[k][A][i] for k in range(4)) for i in range(4)]
            for C in range(4): c[A][B][C] = ip(G, br, E[C])
    # constant frame products: 2 g(D_A B, C) = c(A,B;C) - c(B,C;A) + c(C,A;B)
    return [[[(c[A][B][C]-c[B][C][A]+c[C][A][B])/2 for C in range(4)] for B in range(4)] for A in range(4)], M
R2 = range(2); eps = [[0,1],[-1,0]]
def coef(C):
    ch = [[C[2+i][1][2+j] for j in R2] for i in R2]; cb = [[C[2+i][0][2+j] for j in R2] for i in R2]
    tr = lambda X: X[0][0]+X[1][1]; at = lambda X: X[0][1]-X[1][0]
    hat = lambda X: [[(X[i][j]+X[j][i])/2-(i==j)*tr(X)/2 for j in R2] for i in R2]
    return dict(tr=tr(ch), at=at(ch), hat=hat(ch), trb=tr(cb), atb=at(cb), hatb=hat(cb), xi=[C[1][1][2+i]/2 for i in R2], xib=[C[0][0][2+i]/2 for i in R2],
      om=C[1][1][0]/4, omb=C[0][0][1]/4, eta=[C[0][1][2+i]/2 for i in R2], etab=[C[1][0][2+i]/2 for i in R2], ze=[C[2+i][1][0]/2 for i in R2])
dual = lambda f: [f[1], -f[0]]; wed = lambda f, k: f[0]*k[1]-f[1]*k[0]
def test(x, s, d):
    G = coef(conn(frame, x)[0]); C, M = conn(lambda y: newframe(y, s, d), x); P = coef(C); E = newframe(x, s, d); f, fb, l = F(x, s, d)
    def D(X, fn):
        p = [x[i]+h*X[i] for i in range(4)]; q = [x[i]-h*X[i] for i in range(4)]; return (fn(p)-fn(q))/(2*h)
    d3f = [D(E[0], lambda y: F(y,s,d)[0][i])-sum(f[j]*C[0][2+i][2+j] for j in R2) for i in R2]
    div = sum(D(E[2+i], lambda y: F(y,s,d)[0][i])-sum(f[j]*C[2+i][2+i][2+j] for j in R2) for i in R2)
    from mpmath import log
    L = lambda X: D(X, lambda y: log(F(y,s,d)[2])); ff, bb, fbf = dot(f,f), dot(fb,fb), dot(f,fb); df, dfb = dual(f), dual(fb)
    omb = G['omb']+l*L(E[0])/2-dot(fb,G['ze'])/2-dot(fb,G['eta'])/2+fbf*G['omb']-bb*G['om']/4+dot(f,G['xib'])/2+fbf*G['trb']/8+wed(fb,f)*G['atb']/8-bb*G['tr']/8-l*dot(fb,d3f)/4+fbf*dot(fb,P['eta'])/2-bb*dot(f,P['eta'])/4
    eta = [G['eta'][i]+l*d3f[i]/2+fb[i]*G['tr']/4-dfb[i]*G['at']/4-G['omb']*f[i]+fbf*G['eta'][i]/2+dot(fb,G['hat'][i])/2+f[i]*dot(fb,G['ze'])/2-fbf*P['eta'][i]+fb[i]*dot(f,P['eta'])/2 for i in R2]
    eta2 = [eta[i]+fbf*P['eta'][i]/2 for i in R2]   # coefficient -1/2 in place of -1 in front of (fb.f)eta'
    tr = G['tr']+div+dot(f,G['eta'])+dot(f,G['ze'])+dot(fb,G['xi'])+(fbf*G['tr']-dot(fb,df)*G['at'])/4+G['om']*fbf-G['omb']*ff-ff*G['trb']/4-fbf*P['tr']/l/4+wed(fb,f)*P['at']/l/4
    om = G['om']-L(E[1])/l/2+(dot(f,G['ze'])-dot(f,G['etab']))/2-ff*G['omb']/4-G['trb']*ff/8+dot(fb,P['xi'])/l**2/2
    return dict(omb=l*P['omb']-omb, eta=P['eta'][0]-eta[0], eta_half=P['eta'][0]-eta2[0], tr=P['tr']/l-tr, om=P['om']/l-om), P, M
x = [mpf('.3'), mpf('1.45'), mpf('1.1'), mpf('.5')]     # r_- = 0.4 < r < r_+ = 1.6
# (1) inversion
G0 = g(x); E = newframe(x, mpf(2), mpf('.3')); e = frame(x); f, fb, l = F(x, mpf(2), mpf('.3'))
l1 = -ip(G0,E[1],e[0])/2; f1 = [ip(G0,E[1],e[2+i])/l1 for i in R2]; fb1 = [l1*ip(G0,E[0],e[2+i])+l1*ip(G0,E[0],e[0])*f1[i]/2 for i in R2]
err = max([abs(l1-l)]+[abs(f1[i]-f[i])+abs(fb1[i]-fb[i]) for i in R2]); print("inversion error", mp.nstr(err,3)); assert err < 1e-30
# g(e3',e_a), f, lam alone do not determine fb: w = fb+|fb|^2 f/4 has two preimages
f0 = mpf(1); print("two roots of fb+fb^2/4 = -0.5:", [mp.nstr(-2+k*2*sqrt(1-mpf('.5')),6) for k in (1,-1)])
print("frame products", max(abs(test(x,mpf(1),mpf('.1'))[2][A][B]-[[0,-2,0,0],[-2,0,0,0],[0,0,1,0],[0,0,0,1]][A][B]) for A in range(4) for B in range(4)) < 1e-25)
print("residual of the displayed [KS] formulas, (f,fb) -> s(f,fb)"); prev = None
for s in ('1','.1','.01'):
    r = test(x, mpf(s), mpf('.1'))[0]; print("  s", s, {k: mp.nstr(abs(v),3) for k, v in r.items()})
    if prev is not None and s == '.01': print("  ratio per decade", {k: mp.nstr(abs(prev[k]/r[k]) if r[k] else 0,4) for k in r})
    prev = r
b = test(x, mpf(1), mpf(0))[1]
for d in ('1e-3','1e-5'):
    p = test(x, mpf(1), mpf(d))[1]; print("  response/d, d =", d, {k: mp.nstr(abs(p[k]-b[k])/mpf(d),5) for k in ('omb','om','tr','trb')}, "eta", mp.nstr(abs(p['eta'][0]-b['eta'][0])/mpf(d),5))
