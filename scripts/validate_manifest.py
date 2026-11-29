"""Offline validation of a populated project manifest; no dependencies/network."""
import json, sys, math
from pathlib import Path
def validate(data):
    issues=[]
    p=data.get("project",{})
    duration=p.get("duration_s")
    if not isinstance(duration,(int,float)) or not math.isfinite(duration) or duration<=0:
        issues.append("Invalid project duration"); return issues
    shots=data.get("shots",[])
    if not shots: return ["No shots yet (template is not a completed production manifest)."]
    end=0; ids=set()
    for s in shots:
        sid=s.get("id","?")
        if sid in ids: issues.append(f"{sid}: duplicate ID")
        ids.add(sid)
        a,b=s.get("in_s"),s.get("out_s")
        if not all(isinstance(x,(int,float)) and math.isfinite(x) for x in (a,b)) or b<=a:
            issues.append(f"{sid}: invalid timeline"); continue
        if abs(a-end)>0.001: issues.append(f"{sid}: gap or overlap before shot")
        end=b
        if s.get("status")=="APPROVED":
            if not s.get("selected_asset_id"): issues.append(f"{sid}: approved but missing asset ID")
            si,so=s.get("source_in_s"),s.get("source_out_s")
            if not all(isinstance(x,(int,float)) and math.isfinite(x) for x in (si,so)) or si<0 or so<=si or abs((so-si)-(b-a))>0.04:
                issues.append(f"{sid}: missing or inconsistent trim (speed changes require manual check)")
            if s.get("qc") not in ("PASS","APPROVED"): issues.append(f"{sid}: approved without passing QC")
    if abs(end-duration)>0.001: issues.append("Timeline does not match requested duration")
    budget=p.get("budget_credits"); spent=p.get("spent_credits",0)
    if isinstance(budget,(int,float)) and isinstance(spent,(int,float)) and spent>budget: issues.append("Budget exceeded")
    return issues
if __name__=="__main__":
    if len(sys.argv)!=2: raise SystemExit("Usage: python validate_manifest.py project.json")
    issues=validate(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")))
    print("\n".join(issues) if issues else "PASS: basic manifest timeline/budget checks (not visual QC)")
    raise SystemExit(bool(issues))
