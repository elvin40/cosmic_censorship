"""stages 2 to 5 on one time axis, all with the accumulation time fixed by stage 5; protocol measurements 1.5.1-1.5.3 and 1.6.1"""
import sys
from anal import *
v5 = float(sys.argv[1]) if len(sys.argv) > 1 else 2.2550e-7; Hs = np.arange(3.6, 4.1, .01)
u5 = v5; u4 = float(np.load('s5base.npz')['u'])+u5; u3 = float(np.load('s4base.npz')['u'])+u4; u2 = float(np.load('s3base.npz')['u'])+u3
S = [('s2', .109, '1', u2, 4.5, 10.8, 1, 8.), ('s3', -.009, '2', u3, 7.8, 14.4, -1, 11.7), ('s4', .052, '1', u4, 11.6, 17.6, 1, 15.5), ('s5', -.028, '2', u5, 15.4, 20.7, -1, 20.7)]
TT = []; tt = []; HH = []; MM = []; EE = []; off = None; prev = None
for F, c, side, us, T0, T1, sg, cut in S:
    r = [x for x in map(json.loads, open(F+'.jsonl')) if x['c'] == c and x['res'] == 'MID'][-1]; b, a = r['b'+side], r['a'+side]; t = thr(r['name'], b, c, 'MID', a, 1e-14, 0., sg)[2]
    T, l, H, M, o = profiles(lambda s: go(r['name'], t, b, c, 'MID', usnap=s), us, T0, T1, per=3.848); E = extrema(o[3][:, 0], o[3][:, 1]); E = E[E[:, 0] < us]; e = np.c_[-np.log(us-E[:, 0]), E[:, 1]]; print(F, 'u* %.10e extrema' % us, e[e[:, 0] < T1].round(3).tolist())
    if prev is not None:
        m = (T < prev[0][-1]-1.5) & (T > T[0]+.1); D = np.array([np.interp(T[m], prev[0], prev[1][:, j]) for j in range(41)]).T-H[m][:, :41]; print('   overlap with the stage before: T %.2f-%.2f rms difference of h %.4f, constant %.4f' % (T[m][0], T[m][-1], D.std(), D.mean()))
    prev = (T, H); lo = TT[-1][-1] if TT else 0; m = (T > lo+1e-3) & (T <= cut); TT.append(T[m]); tt.append(l[m]); HH.append(H[m]); MM.append(M[m]); EE += [x for x in e.tolist() if x[0] > lo and x[0] <= cut]
T = np.concatenate(TT); t = np.concatenate(tt); H = np.concatenate(HH); M = np.concatenate(MM); E = np.array(EE); print('all extrema T', E[:, 0].round(3), 'phi', E[:, 1].round(3)); print('spacing', np.diff(E[:, 0]).round(3), 'swing', np.diff(E[:, 1]).round(3))
C = M[:, 40]/(1-M[:, 40])
for lo in np.arange(6, 17, 1.): 
    w = min(3.848, T[-1]-lo-4.1)
    if w < .7: break
    q, h = match(T, H[:, :41], lo, w, Hs); k = (T >= lo) & (T <= lo+3.848); print('T %.1f + %.2f: H %.2f rms %.4f relative %.3f const %.3f | <a> over T..T+3.848: %.4f  dt %.3f  max mu inside C %.4f' % (lo, w, q[1], q[0], q[0]/h, q[2], np.trapezoid(C[k], t[k])/(t[k][-1]-t[k][0]), t[k][-1]-t[k][0], M[k][:, :41].max()))
m = T > 8; km = known_mismatch(H[m], np.linspace(0, 1.5, 61), np.load('known.npz')); q = km[:, 0]/km[:, 1]; print('known solution, best phase, sign, scale, constant for every slice: ratio min %.3f median %.3f max %.3f; joint rms %.3f of %.3f' % (q.min(), np.median(q), q.max(), np.sqrt((km[:, 0]**2).mean()), np.sqrt((km[:, 1]**2).mean())))
np.savez('stitched.npz', T=T, t=t, H=H, M=M)
