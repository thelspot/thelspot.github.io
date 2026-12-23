import csv, sys, collections
def score(path):
    groups=collections.defaultdict(list)
    for row in csv.DictReader(open(path, encoding='utf-8')):
        if not row['model'] or not row['raw_response']: continue
        try: v=[int(row[k]) for k in ('correctness','evidence','adherence','clarity')]
        except ValueError: continue
        if any(x not in (0,1,2) for x in v): raise ValueError('Invalid score')
        groups[row['model']].append((sum(v),v[0]==2 and v[2]==2 and sum(v)>=7))
    for model, vals in groups.items():
        print(model, 'scored:',len(vals),'mean /8:',round(sum(x[0] for x in vals)/len(vals),2),'pass rate:',round(100*sum(x[1] for x in vals)/len(vals),1))
if __name__=='__main__': score(sys.argv[1])
