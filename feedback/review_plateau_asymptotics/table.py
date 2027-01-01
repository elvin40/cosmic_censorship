"""Summary of choices_*.log: at the last node/returned/smallest, axes L0, then R0; * = lost"""
import re
T={}
for n in ('3','4','5C','6A','7b'):
    for l in open('logs/choices_%s.log'%n):
        lab=l[4:38].strip(); lab=' '.join(lab.split()[:2]) if lab.startswith('random') else lab; T.setdefault(lab,{})[n]=re.findall(r'(L0|R0) ([\d.]+) -> ([\d.]+) \(min ([\d.]+)\) threshold ([\d.]+) (\w+)',l)
for lab,d in T.items(): print('%-13s'%lab,' | '.join('%s '%n+' '.join('%.2f/%.2f/%.2f%s'%(float(x[1]),float(x[2]),float(x[3]),'' if x[5]=='closes' else '*') for x in q) for n,q in d.items()))
