import re,collections,sys
R=collections.defaultdict(dict)
for l in open(sys.argv[1]):
    m=re.match(r'WD=(\S+) NG=\d+ kx (\S+) \| sol (\S+) .*?d (\S+) M (\S+) .*pairs (\d+) \| image outside: (\d+)',l)
    if m: R[(m[1],m[2],m[5])][m[3]+'@'+m[4]]=m[7]+('' if 'mode in cone: True' in l else 'x')
for k in sorted(R): print(k,dict(sorted(R[k].items())))
