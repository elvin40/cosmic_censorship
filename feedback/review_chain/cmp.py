"""table of out/rig_*.json against pathcert/out/box_*.json; coverage with exact rationals"""
import json,glob; from fractions import Fraction as F
at=F(7,16)
for f in sorted(glob.glob('out/rig_*.json')):
    r=json.load(open(f)); a=json.load(open('../pathcert/out/box_'+f.split('rig_')[1])); w=r['sub']; g=lambda k:max(x[k] for x in w)
    for x,y in zip(w,a['sub']): assert x['ok'] and F(x['s'][0])==at and x['s']==y['s'],(f,at); at=F(x['s'][1])
    my=[min((m['meana'] for m in x['mytail'] if m),default=None) for x in w]
    print(r['s'],'residual %.1e'%r['maxres'],'logQ mine %.3e author now %.3e stored %.3e'%(max(x['mine']['q'] for x in w),max(x['author']['q'] for x in w),max(y['errors']['q'] for y in a['sub'])),'ratio %.12f %.12f'%(min(x['ratio_minmax'][0] for x in w),max(x['ratio_minmax'][1] for x in w)),'R_C %.4f <a> %.4f (stored %.4f %.4f)'%(g('RC'),g('meana'),max(y['RC'] for y in a['sub']),max(y['meana'] for y in a['sub'])),'my barrier <a>',None if None in my else round(max(my),4),'margin %.4f'%min(x['margin'] for x in w),'ev %.1e asym %.1e time %.0f'%(r['stat']['ev'],r['stat']['asym'],r['time']))
print('covered to',at)
