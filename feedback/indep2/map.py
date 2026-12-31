import sys
from multiprocessing import Pool
from fam import *
def job(k):
    f, i, j = k; c = np.roll([1., i/NG, j/NG], f); c /= np.linalg.norm(c); t = threshold(c)
    if t is None: return dict(k=k, A=None)
    us, E = summary(t[2], t[3]); return dict(k=k, c=c.tolist(), A=t[0], us=us, ue=E[:, 0].tolist(), pe=E[:, 1].tolist(), mm=float(t[2][3][t[2][3][:, 0] < us, 2].max()))
NG = 8                                                     # half-integer nodes on each of three cube faces cover the half sphere
if __name__ == '__main__':
    F = 'map%d.jsonl' % NG; done = {tuple(json.loads(l)['k']) for l in open(F)} if os.path.exists(F) else set()
    K = [(f, i, j) for f in range(3) for i in range(-NG, NG+1) for j in range(-NG, NG+1)]; K = [k for k in K if k not in done]
    with Pool(8) as p:
        for r in p.imap_unordered(job, K):
            with open(F, 'a') as g: g.write(json.dumps(r)+'\n')
