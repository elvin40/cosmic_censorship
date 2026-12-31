"""Table of a frozen_*.log: solution, phase: pairs outside/tested (u=unsolved)."""
import re,collections,sys
R=collections.defaultdict(lambda:collections.defaultdict(list))
for l in open(sys.argv[1]):
    m=re.match(r'(.*?) \| (INVALID)?.*?sol (\S+).*? d (\S+) M .*pairs (\d+) \| unsolved (\d+) \| image outside: (\d+) worst (.*?) \| .*mode in cone: (\w+)',l)
    if m: R[m[1]][m[3]].append(m[4]+': '+('invalid' if m[2] else m[7]+'/'+m[5]+(' u'+m[6] if m[6]!='0' else '')+(' '+m[8].split(',')[0][:8] if m[7]!='0' else ''))+('' if m[9]=='True' else ' mode out'))
    else: print('?',l[:150])
for k in R:
    print(k)
    for s in sorted(R[k]): print('   ',s,sorted(R[k][s]))
