from stage import *
name, c, sg = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); a0 = float(sys.argv[4]); w = float(sys.argv[5]); B = json.loads(sys.argv[6])
def f(b): t = thr(name, b, c, 'LO', a0, w, 1e-11, sg); return b, t[0], t[1]
if __name__ == '__main__':
    with Pool(8) as p:
        for r in p.imap(f, B): print('b %.2e a %.3e u* %.7f' % r, flush=True)
