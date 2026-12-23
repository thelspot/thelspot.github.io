"""Black-box HTTP integration suite, with isolated SQLite fixtures and restore."""
import json, tempfile, threading, unittest, urllib.request, urllib.error, hashlib
from datetime import datetime, timezone, timedelta
from pathlib import Path
from app import make_server, snapshot, backup, db_open, TARGET

BASE=datetime(2026,12,22,9,tzinfo=timezone.utc)
def timestamp(mins=0): return (BASE+timedelta(minutes=mins)).isoformat()
class Acceptance(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.path=Path(self.tmp.name)/"test.sqlite"; self.now=timestamp()
        self.server=make_server(self.path,clock=lambda:self.now)
        t=threading.Thread(target=self.server.serve_forever,daemon=True); t.start()
        self.addCleanup(self.server.server_close); self.addCleanup(self.server.shutdown)
        self.base=f"http://127.0.0.1:{self.server.server_port}"
    def call(self,method,path,token="demo-alice",data=None,status=200,base=None):
        req=urllib.request.Request((base or self.base)+path,data=None if data is None else json.dumps(data).encode(),
            headers={"Authorization":"Bearer "+token,"Content-Type":"application/json"},method=method)
        try:
            with urllib.request.urlopen(req,timeout=5) as r: code,payload=r.status,json.load(r)
        except urllib.error.HTTPError as r: code,payload=r.code,json.load(r)
        self.assertEqual(code,status,(method,path,payload)); return payload
    def create(self,**extras):
        return self.call("POST","/tickets",data={"subject":"Synthetic issue","body":"Synthetic evidence",**extras},status=201)
    def assigned(self,**extras):
        t=self.create(**extras); path="/tickets/"+t["id"]
        self.call("PATCH",path+"/triage","demo-lead",extras)
        self.call("PATCH",path+"/assign","demo-lead",{"assignee":"agent-a"})
        return t["id"],path
    def fixture(self,id,priority="urgent",response=None,assignee=None,state="new"):
        with db_open(self.path) as c:
            c.execute("INSERT INTO tickets VALUES(?,?,?,?,?,?,?,?,?,?)",
                (id,"alice","private subject "+id,"private body",timestamp(),priority,state,assignee,
                 None if response is None else timestamp(response),None))
    def test_U01_intake(self):
        a,b=self.create(),self.create()
        self.assertNotEqual(a["id"],b["id"]); self.assertEqual(a["created"],timestamp())
        self.call("POST","/tickets",data={"subject":"x"},status=400)
        self.call("POST","/tickets",data={"subject":" ","body":"x"},status=400)
        self.assertEqual(len(snapshot(self.path)["tickets"]),2)
    def test_U02_triage(self):
        t=self.create(billing=True); path="/tickets/"+t["id"]
        r=self.call("PATCH",path+"/triage","demo-lead",{"billing":True,"security":True})
        self.assertEqual(r["priority"],"urgent")
        event=next(x for x in snapshot(self.path)["audit"] if x["action"]=="priority")
        self.assertEqual((event["actor"],event["old_value"],event["new_value"],event["at"]),("lead","high","urgent",timestamp()))
    def test_U03_queue_escalation(self):
        t=self.create(security=True); path="/tickets/"+t["id"]
        self.assertTrue(self.call("GET","/warnings","demo-lead")[0]["unassigned_urgent"])
        self.call("PATCH",path+"/triage","demo-lead",{"security":True})
        self.call("PATCH",path+"/assign","demo-lead",{"assignee":"agent-a"})
        self.assertEqual(self.call("GET","/warnings","demo-lead"),[])
        self.assertEqual(self.call("GET","/tickets?priority=urgent","demo-agent-b"),[])
        self.assertEqual(len(self.call("GET","/tickets?priority=urgent","demo-agent-a")),1)
    def test_U04_resolution(self):
        tid,path=self.assigned()
        self.call("PATCH",path+"/resolve","demo-agent-a",{"resolution":" "},400)
        self.assertEqual(self.call("GET",path,"demo-agent-a")["state"],"in_progress")
        r=self.call("PATCH",path+"/resolve","demo-agent-a",{"resolution":"Resolved synthetic issue"})
        self.assertEqual(r["state"],"resolved")
        event=next(x for x in snapshot(self.path)["audit"] if x["action"]=="state" and x["new_value"]=="resolved")
        self.assertEqual((event["ticket_id"],event["actor"],event["old_value"],event["at"]),(tid,"agent-a","in_progress",timestamp()))
    def test_U05_sla_boundary(self):
        for p,m in TARGET.items():
            self.fixture(p+"-exact",p,m)
            self.fixture(p+"-late",p,m+0.1)
        r=self.call("GET","/report","demo-lead")
        self.assertEqual((r["valid"],r["met"],r["breached"],r["compliance_pct"]),(6,3,3,50))
        for p in TARGET:self.assertEqual((r["priority"][p]["met"],r["priority"][p]["breached"]),(1,1))
    def test_U06_unanswered_warning(self):
        self.fixture("unanswered",assignee="agent-a",state="in_progress")
        self.now=timestamp(60); self.assertEqual(self.call("GET","/warnings","demo-lead"),[])
        self.now=timestamp(61); self.assertTrue(self.call("GET","/warnings","demo-lead")[0]["overdue"])
        r=self.call("GET","/report","demo-lead")
        self.assertEqual((r["missing"],r["valid"],r["compliance_pct"]),(1,0,None))
    def test_U07_negative_write(self):
        tid,path=self.assigned(); before=snapshot(self.path)["tickets"]
        for token in ("demo-viewer","demo-agent-b","demo-alice"):
            self.call("PATCH",path+"/resolve",token,{"resolution":"unauthorized"},403)
        self.assertEqual(snapshot(self.path)["tickets"],before)
        denied=[r for r in snapshot(self.path)["audit"] if r["action"].startswith("denied:PATCH")]
        self.assertEqual({r["actor"] for r in denied},{"viewer","agent-b","alice"})
    def test_U08_cross_customer(self):
        t=self.create()
        self.assertEqual(self.call("GET","/tickets/"+t["id"],"demo-alice")["customer"],"alice")
        error=self.call("GET","/tickets/"+t["id"],"demo-bob",status=403)
        self.assertEqual(error,{"error":"forbidden"})
        self.assertEqual(self.call("GET","/tickets","demo-bob"),[])
    def test_U09_metrics(self):
        for i,r in enumerate([1,20,60,61,None,-1]): self.fixture(str(i),response=r)
        q=self.call("GET","/report","demo-lead")
        self.assertEqual({k:q[k] for k in ["valid","met","breached","missing","invalid","compliance_pct","coverage_pct","median_minutes"]},
                         {"valid":4,"met":3,"breached":1,"missing":1,"invalid":1,"compliance_pct":75,"coverage_pct":66.67,"median_minutes":40})
    def test_U10_assignment_empty(self):
        for i in range(4): self.fixture(str(i),assignee="agent-a" if i<3 else None)
        self.fixture("closed",state="closed",assignee="agent-a")
        q=self.call("GET","/report","demo-lead")
        self.assertEqual((q["open"],q["open_assigned"],q["assignment_pct"],q["compliance_pct"]),(4,3,75,None))
    def test_U11_restore(self):
        tid,path=self.assigned(); self.call("PATCH",path+"/respond","demo-agent-a",{})
        expected=snapshot(self.path)
        image=Path(self.tmp.name)/"backup.sqlite"; restored=Path(self.tmp.name)/"restored.sqlite"
        backup(self.path,image); backup(image,restored)
        self.assertEqual(snapshot(restored),expected)
        with db_open(restored) as c:self.assertEqual(c.execute("PRAGMA integrity_check").fetchone()[0],"ok")
        s=make_server(restored,clock=lambda:self.now); threading.Thread(target=s.serve_forever,daemon=True).start()
        self.addCleanup(s.server_close); self.addCleanup(s.shutdown)
        base=f"http://127.0.0.1:{s.server_port}"
        self.call("PATCH",path+"/resolve","demo-viewer",{"resolution":"denied"},403,base)
        self.assertEqual(snapshot(restored)["tickets"],expected["tickets"])
        self.assertEqual(len(snapshot(restored)["audit"]),len(expected["audit"])+1)
    def test_U12_aggregate_workaround(self):
        t=self.create()
        r=self.call("GET","/aggregate-report","demo-lead")
        self.assertEqual(set(r),{"priority_totals","sla_met","sla_breached","missing_frt","unassigned_open"})
        self.assertNotIn(t["id"],json.dumps(r))
        self.assertNotIn("Synthetic evidence",json.dumps(r))
        self.call("GET","/aggregate-report","demo-viewer",status=403)
        self.assertTrue(any(e["action"]=="aggregate_report_access" for e in snapshot(self.path)["audit"]))
        # Simulated manual follow-up with original ID, no mutation to original row.
        before=snapshot(self.path)["tickets"][0]
        follow=self.create(body="Manual follow-up referencing "+t["id"])
        rows=snapshot(self.path)["tickets"]
        self.assertEqual(next(x for x in rows if x["id"]==t["id"]),before)
        self.assertNotEqual(follow["id"],t["id"])
    def test_R01_unknown_priority_and_negative(self):
        self.fixture("unknown","invalid",10); self.fixture("neg",response=-1); self.fixture("missing",response=None)
        q=self.call("GET","/report","demo-lead")
        self.assertEqual((q["valid"],q["invalid"],q["missing"]),(0,2,1))
    def test_R02_untrusted_role_override(self):
        _,path=self.assigned()
        self.call("PATCH",path+"/resolve","demo-viewer",{"role":"admin","resolution":"fake"},403)
        self.call("GET","/tickets","fake-token",status=401)
    def test_R03_idempotent_first_response(self):
        _,path=self.assigned(); self.now=timestamp(60)
        a=self.call("PATCH",path+"/respond","demo-agent-a",{})
        self.now=timestamp(61); b=self.call("PATCH",path+"/respond","demo-agent-a",{})
        self.assertEqual(a["first_response"],b["first_response"])
        self.assertEqual(self.call("GET","/report","demo-lead")["met"],1)
    def test_R04_terminal_and_deferred(self):
        _,path=self.assigned(); self.call("PATCH",path+"/resolve","demo-agent-a",{"resolution":"fixed"})
        self.call("PATCH",path+"/triage","demo-lead",{"security":True},409)
        self.call("PATCH",path+"/reopen","demo-admin",{},404)
        self.call("GET","/export","demo-admin",status=404)
    def test_R05_validations(self):
        self.call("POST","/tickets",data={"subject":"x","body":"y","security":"false"},status=400)
        t=self.create(); self.call("PATCH","/tickets/"+t["id"]+"/assign","demo-lead",{"assignee":"agent-a"},409)
        self.call("PATCH","/tickets/"+t["id"]+"/assign","demo-lead",{"assignee":"bogus"},400)
    def test_R06_malformed_assignee_type(self):
        t=self.create(); path="/tickets/"+t["id"]
        self.call("PATCH",path+"/triage","demo-lead",{})
        before=snapshot(self.path)["tickets"]
        self.call("PATCH",path+"/assign","demo-lead",{"assignee":["agent-a"]},400)
        self.assertEqual(snapshot(self.path)["tickets"],before)
if __name__=="__main__": unittest.main(verbosity=2)
