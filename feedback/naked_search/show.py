import json,sys
for f in sys.argv[1:]:
    for l in open(f):
        o=json.loads(l)
        if 'err' in o: print(f,o);continue
        L=o['line'];print(f.split('/')[-1][:-6],o['k'],o['t'],''.join('.#?!'[x[1]] for x in L),{a:(round(b,3) if isinstance(b,float) else b) for a,b in o['q'].items()})
        for p in o['peaks']: print('    %2d p=%.6g D=%.2f base=%.2f law=%s w=%s cls=%s V=%.3g R=%g %s'%(p['kind'],p['p'],p['D'],p['base'],[x and round(x[0],3) for x in p['law']],['%.0e'%x if x else None for x in p['width'].values()],p['cls'],p['V'],p['R'],p['conv']))
