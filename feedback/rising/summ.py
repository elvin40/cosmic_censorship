import json,sys
N=int(sys.argv[1])
for cl in sys.argv[2:]:
    L=[json.loads(l) for l in open('st/%s.jsonl'%cl)]; print(cl,len(L),{k:sum(x['st'][:5]==k for x in L) for k in {x['st'][:5] for x in L}})
    for x in sorted([x for x in L if 'q' in x],key=lambda x:x['q']['c'])[:N]:
        q,z=x['q'],x['q0']; print('%4d %-6s c %.1e r %.1e P %.4f a %.4f kap %.4f rate %.3f %.3f %.3f osz %.3f | P0 %.2f a0 %.3f rmin0 %.3f c0 %.2f  %ds'%(x['sd'],x['st'],q['c'],q['r'],q['P'],q['am'],q['kap'],q['rmin'],q['rmean'],q['rmax'],x['osz'],z['P'],z['am'],z['rmin'],z['c'],x['t']))
