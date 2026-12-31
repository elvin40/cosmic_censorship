from kern import *
for a in sys.argv[2:]:
    nm,ref=(a.split(':')+['1'])[:2]
    for g in (float(v) for v in sys.argv[1].split(',')):
        o=G(nm,g,float(ref),START,gam=GAM)
        if not o.ok: print(a,'g',g,'m>0 fails'); continue
        q=KR(o); s='%s g %.2f x_i max %.3f |K_rho| %.3g |K_eta| %.3g'%(a,g,o.xi.max(),abs(q.Kc[:,q.N0:q.N0+o.n+1]).sum(1).max(),abs(q.Kc[:,q.N0+o.n+1:]).sum(1).max())
        for b in (.5,):
            for w0 in (1e-5,.05): r=widths(o,q,w0,beta=b); s+=(' | b%.0f w%g: '%(b,w0)+('%.3f,%.3f r%.2f G%.2f'%(r['out'],r['cor'],r['rate'],r['mx'][:,0].max()) if r['ok'] else 'inf'))
        print(s,flush=True)
