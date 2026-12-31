import csv
R={}
for q in csv.reader(open('labels.csv')): R.setdefault((q[3],q[1]),[]).append(q)
for k,v in sorted(R.items()):
    C1=[q for q in v if not (q[0].startswith('power0') or q[0].startswith('log'))]
    for nm,w in (('C1 lines',C1),('rough',[q for q in v if q not in C1])):
        w=[q for q in w if q[20].strip()!='nan']
        if not w: continue
        f=lambda i:[(float(q[i]),q[0],q[2]) for q in w if q[i]]
        P=[(float(q[17]),q[0],q[2],q[18]) for q in w if float(q[17])>0]
        print('positive Fss:',P);print(k,nm,len(w),'max Fss/|Fs|',max(f(17)),'min kap/(e^K-1)',min(f(20)),'min ploc K>1',min(f(8),default=None),'maxK',max(f(21)))
