import json,sys
for l in sorted(open(sys.argv[1])):
    q=json.loads(l)
    print(q['name'],*( [q['P'],'a',q['a'],'CE',q['CE'],'r',q['r'][:3],'prev',q['prev'][:1],'1-a',round(1-q['a'],3),'win',list(q['win'].values()),'gapwin',q.get('gap'),'xmin',q['xmin']] if q['ok'] else [q.get('err')]))
