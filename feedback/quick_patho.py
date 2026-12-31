"""Two quick tests with pathological profiles.
1. Exterior of a self-similar singular cone (wcc/noise_cone.py, a0=.65, e=1.857): deterministic disturbance amp*f(v/SM),
   f = power v^p (p<e, p>e), exp(-1/x) flat, Fabius function. Reports trapping time t (scale e^-t) or None.
2. Cantor-function initial data in the full evolution (review_scan/dn.py): threshold amplitude vs grid, and ordering of Kc in amplitude,
   against a linear ramp with the same taper."""
import sys, numpy as np
sys.path.insert(0, 'wcc'); sys.path.insert(0, 'review_scan')

def fabius(x, m=14, it=40):
    g = np.linspace(0, 1, 2**m + 1); f = g.copy(); d = g[1]
    for _ in range(it):
        # f'(x)=2f(2x) on [0,1/2], f(1-x)=1-f(x)
        d2 = np.where(g <= .5, 2*np.interp(2*g, g, f), 2*(1-np.interp(2*g-1, g, f)))
        f = np.r_[0, np.cumsum((d2[1:]+d2[:-1])/2*d)]; f /= f[-1]
    return np.interp(x, g, f)

def cantor(x, depth=40):
    x = np.clip(np.asarray(x, float), 0, 1).copy(); y = np.zeros_like(x); done = np.zeros(x.shape, bool); w = .5
    for _ in range(depth):
        x = x*3; d = np.floor(x); d = np.where(d > 2, 2, d); x = x-d
        y += np.where(done, 0, np.where(d == 1, w, w*(d == 2))); done |= d == 1; w /= 2
    return y

def test1():
    import noise_cone as nc
    b = nc.bg(); x = nc.v/nc.SM
    prof = {'power p=1.0 (<e)': x**1., 'power p=1.5 (<e)': x**1.5, 'power p=2.5 (>e)': x**2.5, 'power p=4 (>e)': x**4,
            'flat exp(1-1/x)': np.exp(1-1/x), 'Fabius': fabius(x)}
    print('test 1: e = %.3f, background alone trapped before t=30: %s' % (nc.e, nc.run(b, 30)[0]))
    for name, f in prof.items():
        out = []
        for amp in (20, 5, 1, .2, .04, .008):
            t = nc.run(b+amp*f, 30)[0]; out.append('%g:%s' % (amp, 'none' if t is None else '%.1f' % t))
        print('  %-18s' % name, '  '.join(out), flush=True)

def test2():
    import dn
    taper = lambda v: np.where(v < 1, 1., np.where(v < 2, np.cos(np.pi*(v-1)/2)**2, 0.))
    profs = {'cantor': lambda v: cantor(v)*taper(v), 'ramp': lambda v: np.clip(v, 0, 1)*taper(v)}
    print('test 2: threshold amplitude (bisection to 1e-7) and Kc at fractions of threshold')
    for name, P in profs.items():
        for N in (601, 1201, 2401):
            v = dn.grid(3., N); h = P(v); lo, hi = 0., 20.
            assert dn.run(v, hi*h)[0] == 1
            while hi-lo > 1e-7:
                m = (lo+hi)/2
                if dn.run(v, m*h)[0] == 0: lo = m
                else: hi = m
            ks = [np.nanmax(dn.run(v, f*lo*h)[2]) for f in (.2, .4, .6, .8, .9, .97, .99, .999)]
            print('  %-6s N=%4d threshold %.6f  max Kc at .2,.4,.6,.8,.9,.97,.99,.999: %s  increasing: %s' % (name, N, lo, np.round(ks, 3), bool(np.all(np.diff(ks) > 0))), flush=True)

if __name__ == '__main__':
    x = np.array([0, .25, .5, .75, 1]); assert np.allclose(fabius(x), [0, 5/72, .5, 67/72, 1], atol=2e-4), fabius(x)
    assert np.allclose(cantor(np.array([0, 1/3, .5, 2/3, 1, 1/9])), [0, .5, .5, .5, 1, .25])
    test1(); test2()
