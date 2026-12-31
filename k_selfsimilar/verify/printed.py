# Singh-Zheng printed (5.2)-(5.4), typed literally, evaluated on exact solutions T, S, G_sigma.
import numpy as np
from modes import BG
from checks import exact

def printed(bg, y, sig, v, fix53=False, fix54=False):
    z, b, mu = bg.at(y); k, q = bg.k, bg.q
    R, R1, R2, P, P1, P2, M, M1 = b
    a0, a1, a2, b0, b1, b2, c0 = v[:7]
    g = mu/(1 - mu); nu = -R + q*z*R1; dsr = -R; Dphi = k + q*z*P1; Psik = R*P
    e52 = (q*z*a2 + (q + sig - g*(dsr + 2*q*z*R1)/R)*a1 + (-g*R1/R*sig + mu*(2 - mu)/(1 - mu)**2*nu*R1/R**2)*a0
           - 2/(1 - mu)**2*nu*R1/R**2*c0)
    cr1 = -(g*Psik*nu/R**2 + k) if not fix53 else -(g*Psik*(dsr + 2*q*z*R1)/R**2 - k)
    e53 = (q*z*b2 + (q + sig)*b1 - g*nu*R1/R**2*b0 + cr1*a1
           + (mu*(3 - 2*mu)/(R**3*(1 - mu)**2)*nu*R1 - R1/R**2*g*sig)*Psik*a0 - 2*Psik*nu*R1/(R**3*(1 - mu)**2)*c0)
    t = (1 - mu)*P if not fix54 else (1 - mu)*Dphi*P
    e54 = (sig*c0 + (R/nu*Dphi**2 - q*z*R/R1*P1**2)*c0
           - (1 - mu)*R/nu*Dphi*(sig*b0 + q*z*b1) + q*z*(1 - mu)*R/R1*P1*b1 + (1 - mu)*Dphi*b0 - (1 - mu)*q*z*P1*b0
           + (1 - mu)*(0.5*R**2*(Dphi/nu)**2 + R*Dphi/nu*P)*(sig*a0 + q*z*a1)
           - q*z*(0.5*(R/R1)**2*P1**2 + R/R1*P1*P)*(1 - mu)*a1
           - (R*mu/2*Dphi**2/nu + t + (1 - mu)*k*R*Dphi/nu)*a0
           + q*z*(0.5*R/R1*P1**2*mu + (1 - mu)*P1*P)*a0)
    return np.array([e52, e53, e54])

if __name__ == '__main__':
    bg = BG(0.1)
    for kind, sig in (('T', -1.0), ('S', -1.0), ('G', -0.8), ('G', -0.4)):
        for y in (-0.3, -2.0):
            v = np.array(exact(bg, y, kind, sig)); sc = np.abs(v).max()
            print(kind, sig, y, 'as printed', printed(bg, y, sig, v)/sc,
                  '| (5.3) corrected', printed(bg, y, sig, v, True)[1]/sc, '| (5.4) corrected', printed(bg, y, sig, v, False, True)[2]/sc)
