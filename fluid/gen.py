import json
for r in sorted(json.load(open('sweep_64.json')),key=lambda r:r['w']):
    l,s,i0,c,i=r['lam'],r['sonic'],r['sup_in_sonic'],r['cone'],r['sup_in_cone']; f=lambda a:f"{a:.5f}"; m=lambda a:f"{a/(1+a):.4f}"
    print('| '+' | '.join(['1/3' if abs(r['w']-1/3)<1e-9 else f"{r['w']:g}",f"{l:.5f}",f"{1/l:.4f}",f(s),f(i0),f(c),f(i),f"{l/i:.4g}",f"{l/c:.4g}",f"{l/s:.4g}",m(s),m(c),m(i)])+' |')
