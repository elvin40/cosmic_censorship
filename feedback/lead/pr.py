import csv,sys,numpy as np
R=[l for l in csv.reader(open(sys.argv[1])) if len(l)>3]; R.sort(key=lambda l:(int(l[2]),float(l[1]),float(l[0])))
for l in R: print('N%s j%.5f i%.6f A %.6f u* %.4f v %.4f'%(l[2],float(l[1]),float(l[0]),*map(lambda s:float(s.strip(")")),l[3:6])),' '.join('(%s|%s|%s)'%x[1:] for x in eval(l[6])[1:]))
