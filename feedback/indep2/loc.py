import sys
from multiprocessing import Pool
from fam import *
from ana import phase
def cc(i, j): c = np.array([1., i/8, j/8]); return c/np.linalg.norm(c)
def job(k):
    t = threshold(cc(*k), A0=1.1, fac=1.08)
    us, E = summary(t[2], t[3]); return dict(k=k, A=t[0], us=us, ue=E[:, 0].tolist(), pe=E[:, 1].tolist())
if __name__ == '__main__':
    i0, i1, j0, j1, n = map(float, sys.argv[1:6]); n = int(n); F = 'loc.jsonl'
    done = {tuple(r['k']): r for r in map(json.loads, open(F))} if os.path.exists(F) else {}
    I = np.linspace(i0, i1, n).round(6).tolist(); J = np.linspace(j0, j1, n).round(6).tolist(); K = [(a, b) for a in I for b in J if (a, b) not in done]
    with Pool(8) as p:
        for r in p.imap_unordered(job, K):
            done[tuple(r['k'])] = r; open(F, 'a').write(json.dumps(r)+'\n')
    for w in 'up':
        print('       '+' '.join('%6.2f' % b for b in J))
        for a in I: print('%6.3f ' % a+' '.join('%6.3f' % (done[a, b]['us'] if w == 'u' else phase(done[a, b]['us'], done[a, b]['ue'], done[a, b]['pe'])[0]) for b in J))
