"""ResolveDesk synthetic QA lab: stdlib HTTP API and SQLite.
Local-only demo tokens are not production authentication. Never expose externally.
"""
import argparse, json, sqlite3, uuid
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit, parse_qs
from pathlib import Path

USERS = {"demo-alice": ("alice","customer"), "demo-bob": ("bob","customer"),
         "demo-agent-a": ("agent-a","agent"), "demo-agent-b": ("agent-b","agent"),
         "demo-viewer": ("viewer","viewer"), "demo-lead": ("lead","lead"),
         "demo-admin": ("admin","admin")}
TARGET = {"urgent":60,"high":240,"normal":1440}
def utc(): return datetime.now(timezone.utc).isoformat()
def db_open(path):
    c = sqlite3.connect(path); c.row_factory=sqlite3.Row
    return c
def init(path):
    with db_open(path) as c:
        c.executescript("""CREATE TABLE IF NOT EXISTS tickets(
        id TEXT PRIMARY KEY, customer TEXT NOT NULL, subject TEXT NOT NULL, body TEXT NOT NULL,
        created TEXT NOT NULL, priority TEXT NOT NULL, state TEXT NOT NULL, assignee TEXT,
        first_response TEXT, resolution TEXT);
        CREATE TABLE IF NOT EXISTS audit(id INTEGER PRIMARY KEY AUTOINCREMENT,
        ticket_id TEXT, actor TEXT NOT NULL, action TEXT NOT NULL, old_value TEXT,
        new_value TEXT, at TEXT NOT NULL);""")
def audit(c, ticket, actor, action, old=None, new=None, at=None):
    c.execute("INSERT INTO audit(ticket_id,actor,action,old_value,new_value,at) VALUES(?,?,?,?,?,?)",
              (ticket,actor,action,old,new,at or utc()))
def priority(security,billing): return "urgent" if security else "high" if billing else "normal"
def elapsed(start,end):
    return (datetime.fromisoformat(end)-datetime.fromisoformat(start)).total_seconds()/60
def report(tickets):
    counts={k:{"valid":0,"met":0,"breached":0,"missing":0,"invalid":0} for k in TARGET}
    valid=met=missing=invalid=0; durations=[]
    for t in tickets:
        p=t["priority"]; r=t["first_response"]
        if p not in TARGET:
            invalid+=1; continue
        if not r:
            missing+=1; counts[p]["missing"]+=1; continue
        try: mins=elapsed(t["created"],r)
        except (ValueError,TypeError): mins=-1
        if mins<0:
            invalid+=1; counts[p]["invalid"]+=1; continue
        valid+=1; durations.append(mins); counts[p]["valid"]+=1
        if mins<=TARGET[p]: met+=1; counts[p]["met"]+=1
        else: counts[p]["breached"]+=1
    n=len(tickets); opened=[t for t in tickets if t["state"] not in ("closed","resolved")]
    assigned=sum(bool(t["assignee"]) for t in opened)
    durations.sort()
    median=None if not durations else (durations[(valid-1)//2]+durations[valid//2])/2
    pct=lambda a,b: round(100*a/b,2) if b else None
    return {"total":n,"valid":valid,"met":met,"breached":valid-met,"missing":missing,
            "invalid":invalid,"compliance_pct":pct(met,valid),"coverage_pct":pct(valid,n),
            "median_minutes":median,"priority":counts,"open":len(opened),"open_assigned":assigned,
            "assignment_pct":pct(assigned,len(opened))}
def snapshot(path):
    with db_open(path) as c:
        return {t:[dict(r) for r in c.execute("SELECT * FROM "+t+" ORDER BY id")] for t in ("tickets","audit")}
def backup(src,dest):
    with db_open(src) as source, db_open(dest) as target:
        source.backup(target)
def can_read(t,user,role):
    if role=="customer": return t["customer"]==user
    if role=="agent": return t["assignee"]==user
    return role in ("lead","admin","viewer")
def can_write(t,user,role): return role=="admin" or (role=="agent" and t["assignee"]==user)
class API(BaseHTTPRequestHandler):
    def log_message(self,*args): pass
    def send(self,status,payload):
        if hasattr(self,"active_db"): self.active_db.commit()
        raw=json.dumps(payload,sort_keys=True).encode()
        self.send_response(status); self.send_header("Content-Type","application/json")
        self.send_header("Content-Length",str(len(raw))); self.end_headers(); self.wfile.write(raw)
    def do_GET(self): self.dispatch("GET")
    def do_POST(self): self.dispatch("POST")
    def do_PATCH(self): self.dispatch("PATCH")
    def dispatch(self, method):
        ident=USERS.get(self.headers.get("Authorization","").removeprefix("Bearer "))
        if not ident: return self.send(401,{"error":"unauthenticated"})
        actor,role=ident; url=urlsplit(self.path); parts=url.path.strip("/").split("/")
        payload={}
        if method!="GET":
            try:
                size=int(self.headers.get("Content-Length","0"))
                if not 0<size<=16384: raise ValueError()
                payload=json.loads(self.rfile.read(size))
                if not isinstance(payload,dict): raise ValueError()
            except (ValueError,TypeError): return self.send(400,{"error":"invalid_json"})
        now=self.server.clock()
        with db_open(self.server.db) as c:
            self.active_db=c
            def deny(ticket=None):
                audit(c,ticket,actor,"denied:"+method+":"+url.path,at=now)
                return self.send(403,{"error":"forbidden"})
            if parts==["tickets"] and method=="POST":
                if role not in ("customer","admin"): return deny()
                if any(not isinstance(payload.get(k),str) or not payload[k].strip() for k in ("subject","body")):
                    return self.send(400,{"error":"subject_and_body_required"})
                if any(type(payload.get(k,False)) is not bool for k in ("security","billing")):
                    return self.send(400,{"error":"invalid_flags"})
                tid=uuid.uuid4().hex
                p=priority(payload.get("security",False),payload.get("billing",False))
                c.execute("INSERT INTO tickets VALUES(?,?,?,?,?,?,?,?,?,?)",
                          (tid,actor,payload["subject"],payload["body"],now,p,"new",None,None,None))
                audit(c,tid,actor,"create",None,"new",now)
                return self.send(201,dict(c.execute("SELECT * FROM tickets WHERE id=?",(tid,)).fetchone()))
            if parts==["tickets"] and method=="GET":
                rows=[dict(r) for r in c.execute("SELECT * FROM tickets ORDER BY id")]
                rows=[t for t in rows if can_read(t,actor,role)]
                params=parse_qs(url.query)
                for k in ("priority","state","assignee"):
                    if k in params: rows=[t for t in rows if t[k]==params[k][0]]
                return self.send(200,rows)
            if parts in (["report"],["aggregate-report"],["warnings"]) and method=="GET":
                if role not in ("lead","admin"): return deny()
                rows=[dict(r) for r in c.execute("SELECT * FROM tickets")]
                if parts==["report"]: return self.send(200, report(rows))
                if parts==["aggregate-report"]:
                    r=report(rows)
                    audit(c,None,actor,"aggregate_report_access",at=now)
                    return self.send(200,{"priority_totals":{p:sum(t["priority"]==p for t in rows) for p in TARGET},
                        "sla_met":r["met"],"sla_breached":r["breached"],"missing_frt":r["missing"],
                        "unassigned_open":r["open"]-r["open_assigned"]})
                warnings=[{"id":t["id"],"overdue":not t["first_response"] and t["priority"] in TARGET
                     and elapsed(t["created"],now)>TARGET[t["priority"]],"unassigned_urgent":t["priority"]=="urgent" and not t["assignee"]}
                     for t in rows if t["state"] not in ("closed","resolved")]
                return self.send(200,[w for w in warnings if w["overdue"] or w["unassigned_urgent"]])
            if len(parts) in (2,3) and parts[0]=="tickets":
                tid=parts[1]; row=c.execute("SELECT * FROM tickets WHERE id=?",(tid,)).fetchone()
                if not row: return self.send(404,{"error":"not_found"})
                t=dict(row); action=parts[2] if len(parts)==3 else None
                if method=="GET" and action is None:
                    if not can_read(t,actor,role): return deny(tid)
                    return self.send(200,t)
                if method!="PATCH": return self.send(405,{"error":"method"})
                if action in ("triage","assign"):
                    if role not in ("lead","admin"): return deny(tid)
                elif action in ("respond","resolve"):
                    if not can_write(t,actor,role): return deny(tid)
                else: return self.send(404,{"error":"unknown_action"})
                if t["state"] in ("closed","resolved"): return self.send(409,{"error":"terminal_state"})
                updates={}
                if action=="triage":
                    if any(type(payload.get(k,False)) is not bool for k in ("security","billing")):
                        return self.send(400,{"error":"invalid_flags"})
                    updates={"priority":priority(payload.get("security",False),payload.get("billing",False))}
                    if t["state"]=="new": updates["state"]="triaged"
                elif action=="assign":
                    assignee=payload.get("assignee")
                    if not isinstance(assignee,str) or assignee not in {u for u,r in USERS.values() if r=="agent"}: return self.send(400,{"error":"invalid_assignee"})
                    if t["state"]=="new": return self.send(409,{"error":"triage_required"})
                    updates={"assignee":assignee,"state":"in_progress"}
                elif action=="respond":
                    if t["state"]!="in_progress": return self.send(409,{"error":"assignment_required"})
                    if not t["first_response"]: updates={"first_response":now}
                elif action=="resolve":
                    if t["state"]!="in_progress": return self.send(409,{"error":"assignment_required"})
                    res=payload.get("resolution")
                    if not isinstance(res,str) or not res.strip(): return self.send(400,{"error":"resolution_required"})
                    updates={"state":"resolved","resolution":res}
                for k,v in updates.items():
                    if t[k]!=v:
                        c.execute("UPDATE tickets SET "+k+"=? WHERE id=?",(v,tid))
                        audit(c,tid,actor,k,t[k],v,now)
                return self.send(200,dict(c.execute("SELECT * FROM tickets WHERE id=?",(tid,)).fetchone()))
            return self.send(404,{"error":"not_found"})
def make_server(path, port=0, clock=utc):
    init(path); s=ThreadingHTTPServer(("127.0.0.1",port),API); s.db=str(path); s.clock=clock; return s
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("--db",default="demo.sqlite"); p.add_argument("--port",type=int,default=8765)
    args=p.parse_args(); server=make_server(Path(args.db),args.port)
    print("Local synthetic lab at http://127.0.0.1:"+str(args.port),flush=True); server.serve_forever()
