"""Type-generic vector fields (float, arb, acb, arb_series, Dual).
Background: rho = thR/R, H = R thPhi/thR, Phi; th = t d/dt, t = -z.
Linear column y = (r, th r, W, th W, m), th y = (A0 + sigma A1) y  (same system as kss.linmat)."""

def g_of(k, q, rho, H):
    P = k + q*rho*H
    return P*P/(1 - q*rho) + q*H*H*rho

def bulk(k, q, sig, U, ncol):
    rho, H, Phi = U[:3]
    out = [rho - rho*rho*(1 + 2*k*H + H*H), (k*k/q)*(H - 1/k) + rho*H*(H*H + 2*k*H - 1), rho*H]
    g = g_of(k, q, rho, H); w1 = 1 - q*rho; v = -g*rho*w1; ig = 1/(1 + g)
    for c in range(ncol):
        r, r_, W, W_, m = U[3 + 5*c:8 + 5*c]
        X = rho*((w1*g*(2 + g) + sig*g)*r - 2*w1*(1 + g)*(1 + g)*m) + g*(2*q*rho - 1)*r_
        out += [r_, (X - sig*r_)/q, W_, (Phi*X - k*r_ + v*(W - Phi*r) - sig*W_)/q,
                (H*(Phi*rho*r - Phi*r_ - rho*W + W_) - H*H*r_/2)*ig + H*H*rho*(g*ig/2*r - m)]
    return out

def center(k, q, sig, x, v, ncol):
    """x dv/dx = center(...), v = (rt, eta, Phi, Y...), rt = -x rho, eta = H/x, Y = (r/x, th r, W/x, th W, m/x^2)."""
    rt, eta, Phi = v[:3]
    i1 = 1/(1 - x)
    out = [rt - (x*rt + rt*rt*(1 + 2*k*x*eta + x*x*eta*eta))*i1,
           -eta - ((k*k/q)*x*eta - k/q - rt*eta*(x*x*eta*eta + 2*k*x*eta - 1))*i1,
           x*rt*eta*i1]
    P = k - q*rt*eta
    g = x*(P*P/(x + q*rt) - q*eta*eta*rt); a = (x + q*rt)*rt; ig = 1/(1 + g)
    Xr = -a*g*(2 + g) - sig*g*rt*x; Xt = -g*(2*q*rt + x); Xm = 2*a*(1 + g)*(1 + g)*x
    for c in range(ncol):
        Y0, Y1, Y2, Y3, Y4 = v[3 + 5*c:8 + 5*c]
        XY = Xr*Y0 + Xt*Y1 + Xm*Y4
        B1 = (XY - sig*x*Y1)/q
        B3 = (Phi*XY - g*a*Phi*Y0 - k*x*Y1 + g*a*Y2 - sig*x*Y3)/q
        B4 = ((-eta*rt*Phi - x*eta*eta*rt*g/2)*Y0 + (-eta*Phi - x*eta*eta/2)*Y1 + eta*rt*Y2 + eta*Y3)*ig + x*x*eta*eta*rt*Y4
        out += [-Y0 - Y1*i1, -B1*i1, -Y2 - Y3*i1, -B3*i1, -2*Y4 - B4*i1]
    return out

def to_bulk(x, v, ncol):
    U = [-v[0]/x, x*v[1], v[2]]
    for c in range(ncol):
        Y = v[3 + 5*c:8 + 5*c]; U += [x*Y[0], Y[1], x*Y[2], Y[3], x*x*Y[4]]
    return U
