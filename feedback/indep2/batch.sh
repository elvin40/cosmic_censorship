.venv/bin/python stage.py s5.jsonl "$(.venv/bin/python a3.py s5.jsonl s5base.npz MID 1e-14 1e-9 27 8e-4 -.018 -.021 -.0235 -.025 -.0265 -.028 -.0295 -.031)" > s5m.log 2>&1
.venv/bin/python -c "
import json,subprocess
J=[]
for F,c in (('s2.jsonl',.109),('s3.jsonl',-.009),('s4.jsonl',.05)):
    r=[x for x in map(json.loads,open(F)) if x['c']==c and x['res']=='MID'][-1]; sg=-1 if F=='s3.jsonl' else 1
    J=[[r['name'],c,r['b']-2e-5,r['b']+2e-5,'HI',r['a1'],2e-5,1e-14,sg,1e-9,26]]; open('hi_'+F+'.json','w').write(json.dumps(J))
"
for s in s2 s3 s4; do .venv/bin/python stage.py $s.jsonl "$(cat hi_$s.jsonl.json)" > hi_$s.log 2>&1 & done; wait
