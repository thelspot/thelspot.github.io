import csv,statistics
rows=list(csv.DictReader(open('tickets.csv')))
for p in ('all','urgent','high','normal'):
    group=[r for r in rows if p=='all' or r['priority']==p]
    valid=[r for r in group if r['first_response_minutes']!='']
    met=sum(int(r['first_response_minutes'])<=int(r['target_minutes']) for r in valid)
    print(p, 'tickets',len(group),'valid',len(valid),'missing',len(group)-len(valid),'SLA rate',round(100*met/len(valid),1),'median minutes',statistics.median(int(r['first_response_minutes']) for r in valid))
