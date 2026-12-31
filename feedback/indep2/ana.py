import sys
from fam import *
def phase(us, ue, pe):
    ue = np.array(ue); pe = np.array(pe); ok = ue < us; T = -np.log(us-ue[ok]); pe = pe[ok]; s = np.zeros(len(pe))
    if len(pe) < 3: return np.nan, 0
    s = np.where(np.diff(pe, append=pe[-2]) < 0, 0, P0/2)       # maxima 0, minima half a period
    m = np.abs(np.arange(len(T))-(len(T)-2.5)) < 1; z = np.exp(2j*np.pi*(T-s)/P0)[m].mean(); return np.angle(z)/2/np.pi, abs(z)
if __name__ == '__main__':
    F = sys.argv[1]; D = {tuple(r['k']): r for r in map(json.loads, open(F))}; NG = max(k[1] for k in D)
    for f in range(3):
        for w in ('us', 'ph'):
            print('face', f, w)
            for i in range(-NG, NG+1):
                l = '%3d ' % i
                for j in range(-NG, NG+1):
                    r = D.get((f, i, j))
                    if not r or r['A'] is None: l += '    . '; continue
                    l += '%6.2f' % r['us'] if w == 'us' else '%6.2f' % phase(r['us'], r['ue'], r['pe'])[0]
                print(l)
