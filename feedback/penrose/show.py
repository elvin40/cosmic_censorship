import json,glob,numpy as np
for f in sorted(glob.glob('runs/ratio_*.json')):
    d=json.load(open(f)); u=d['u']; c=[x or dict(R=float('nan'),margin=float('nan'),beta=float('nan'),branch=float('nan')) for x in d['checks']]
    print(d['seed'],'start %.2f'%d['start'],'R',['%.4f'%x['R'] for x in c],'margin %.4e beta %.3e branch %s'%(c[-1]['margin'],c[-1]['beta'],c[-1]['branch'] and round(c[-1]['branch'],3)),'mu %.3f %.3f chi %.2f %.2f |c|max %.2f'%(np.exp(u[0]),np.exp(u[1]),u[3],u[5],max(map(abs,u[6:]))),round(d['sec']))
