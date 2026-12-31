"""measurements on a tuned stage run: python anal.py file c side(1|2) u* half_period T0 T1 [sg] [res]
u* counts from the start cone of the stage; T is relative to the same u unit in all stages"""
import sys
from state import *; from stage import go, thr
def known_mismatch(H, x, K):
    """per slice: smallest rms of h(x) - (+-h_known(phase, s x)) - const over phase, sign, and scale s in [.6,1.5], 0<=x<=1"""
    out = []; m = x <= 1+1e-9
    ks = np.where((K['T'] > 4) & (K['T'] < 4+1.7228))[0]; X = np.linspace(0, 1.5, 61)
    Lb = np.array([np.interp(s*x[m], X, K['H'][k]) for s in np.linspace(.6, 1.5, 46) for k in ks[::2]]); Lb -= Lb.mean(1)[:, None]
    for h in H[:, m]:
        h = h-h.mean(); out.append((np.sqrt(np.minimum(((Lb-h)**2).mean(1), ((Lb+h)**2).mean(1)).min()), np.sqrt((h**2).mean())))
    return np.array(out)
if __name__ == '__main__':
    F, c, side, us, P, T0, T1 = sys.argv[1], float(sys.argv[2]), sys.argv[3], *map(float, sys.argv[4:8]); sg = int(sys.argv[8]) if len(sys.argv) > 8 else 1
    r = [x for x in map(json.loads, open(F)) if x['c'] == c][-1]; res = sys.argv[9] if len(sys.argv) > 9 else r['res']; b, a = r['b'+side], r['a'+side]
    t = thr(r['name'], b, c, res, a, 1e-14, 0., sg); f = lambda s: go(r['name'], t[2], b, c, res, usnap=s)
    if us == 0: us = (r['u1']+r['u2'])/2
    T, tt, H, M, o = profiles(f, us, T0, T1, per=P); x = np.linspace(0, 1.5, 61); C = M[:, 40]/(1-M[:, 40])
    E = extrema(o[3][:, 0], o[3][:, 1]); E = E[E[:, 0] < us]; print('u*', us, 'b', b, 'a', t[2]); print('T_ext', (-np.log(us-E[:, 0])).round(4)); print('phi', E[:, 1].round(4))
    if len(sys.argv) > 10:                                      # fit of u*: the value with the best sign-reversed repetition
        for v in us*(1+np.array(json.loads(sys.argv[10]))):
            T, tt, H, M, o = profiles(f, v, T0, T1, per=P); lo = T0+.2; w = T[-1]-lo-1.05*P; q, h = match(T, H[:, :41], lo, w, np.arange(.92*P, 1.05*P, .01)); q2, _ = match(tt, H[:, :41], tt[10], tt[-1]-tt[10]-1.05*P, np.arange(.92*P, 1.05*P, .01))
            C = M[:, 40]/(1-M[:, 40]); k = (T >= lo) & (T <= lo+q[1]); print('u* %.6e window %.2f + %.2f rms %.4f H %.2f const %.3f rms h %.3f | in t: rms %.4f H %.2f | <a> %.4f max mu in C %.4f T_ext %s' % (v, lo, w, *q, h, q2[0], q2[1], np.trapezoid(C[k], tt[k])/(tt[k][-1]-tt[k][0]), M[:, :41].max(), (-np.log(v-E[:2, 0])).round(3)), flush=True)
        sys.exit()
    for lo in np.arange(T0, T[-1]-P, .5): k = (T >= lo) & (T <= lo+P); print('T %.2f..+P: <a> %.4f  dt %.4f  max mu inside C %.4f  a range %.3f %.3f' % (lo, np.trapezoid(C[k], tt[k])/(tt[k][-1]-tt[k][0]), tt[k][-1]-tt[k][0], M[k][:, :41].max(), C[k].min(), C[k].max()))
    km = known_mismatch(H, x, np.load('known.npz')); q = km[:, 0]/km[:, 1]; print('mismatch with known solution / rms of slice: min %.3f median %.3f max %.3f; joint rms %.3f of %.3f' % (q.min(), np.median(q), q.max(), np.sqrt((km[:, 0]**2).mean()), np.sqrt((km[:, 1]**2).mean())))
    np.savez('prof_%s_%s_%s_%s.npz' % (F[:-6], c, side, res), T=T, t=tt, H=H, M=M, us=us)
