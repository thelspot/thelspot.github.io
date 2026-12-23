"""Independent baseline recomputation from previously published synthetic dataset."""
import csv, json, statistics, sys
from pathlib import Path
source=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[2]/"analytics"/"tickets.csv"
with source.open(newline="") as f: rows=list(csv.DictReader(f))
targets={"urgent":60,"high":240,"normal":1440}
assert len({r["ticket_id"] for r in rows})==len(rows)
valid=[]; missing=invalid=0
for r in rows:
    p=r["priority"]
    if p not in targets or int(r["target_minutes"])!=targets[p]: invalid+=1; continue
    if r["first_response_minutes"]=="": missing+=1; continue
    m=int(r["first_response_minutes"])
    if m<0: invalid+=1; continue
    valid.append((p,m))
met=sum(m<=targets[p] for p,m in valid)
urgent=[m for p,m in valid if p=="urgent"]
opened=[r for r in rows if r["status"] in ("Open","In progress")]
assigned=sum(r["agent"]!="Unassigned" and bool(r["agent"]) for r in opened)
out={"unique_tickets":len(rows),"valid":len(valid),"met":met,"missing":missing,"invalid":invalid,
     "sla_pct":round(100*met/len(valid),2),"coverage_pct":round(100*len(valid)/len(rows),2),
     "median_minutes":statistics.median(m for p,m in valid),
     "urgent_valid":len(urgent),"urgent_met":sum(m<=60 for m in urgent),
     "urgent_pct":round(100*sum(m<=60 for m in urgent)/len(urgent),2),
     "open":len(opened),"open_assigned":assigned,"assignment_pct":round(100*assigned/len(opened),2)}
print(json.dumps(out,indent=2))
