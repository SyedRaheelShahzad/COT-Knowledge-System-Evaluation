import argparse
from decimal import Decimal
from collections import Counter
from common import checked_table,unique,show

def audit(root):
    metrics=checked_table(root,"D16","metric_register")
    controls=checked_table(root,"D16","synthetic_integrity_controls")
    scopes=checked_table(root,"D16","evidence_admission_sensitivity")
    coords=checked_table(root,"D16","coordinate_coverage")
    omitted=checked_table(root,"D16","not_measured")
    unique(metrics,"metric_id");unique(controls,"control");unique(scopes,"scenario_id");unique(coords,"coordinate_address")
    for m in metrics:
        n,d=Decimal(m["numerator"]),Decimal(m["denominator"])
        if not (0<=n<=d and d>0):raise ValueError("Invalid registered ratio")
        if abs(100*n/d-Decimal(m["rate_percent"]))>Decimal("0.00005"):raise ValueError(f"Rate mismatch {m['metric_id']}")
        if m["measurement_kind"]=="structural_gate" and (m["assessment"]=="pass")!=(n==d):raise ValueError("Gate mismatch")
    base=int(scopes[0]["retained_triples"]);nodes=int(scopes[0]["retained_nodes"])
    for s in scopes:
        if int(s["retained_triples"])+int(s["excluded_triples"])!=base:raise ValueError("Scenario total mismatch")
        if int(s["nonisolated_nodes"])+int(s["isolated_nodes"])!=nodes or int(s["retained_nodes"])!=nodes:raise ValueError("Scenario nodes mismatch")
    for c in controls:
        ok=c["expected_all_records_pass"]==c["observed_all_records_pass"]
        if (c["result"]=="PASS")!=ok:raise ValueError("Control result mismatch")
    all_three=sum(int(c["all_three_core_modalities"]) for c in coords)
    return {"status":"PASS","metrics":len(metrics),"structural_gates":sum(x["measurement_kind"]=="structural_gate" for x in metrics),"control_records":len(controls),"scenarios":len(scopes),"coordinates":len(coords),"coordinates_with_all_three_reported_modalities":all_three,"unmeasured_dimensions":len(omitted),"measurement_kinds":dict(Counter(x["measurement_kind"] for x in metrics)),"limits":"Rechecks arithmetic and internal consistency of published D16 reports; does not rerun D12 graph or certify philosophical accuracy."}
def main():
    p=argparse.ArgumentParser();p.add_argument("--root",required=True);a=p.parse_args();show(audit(a.root))
if __name__=="__main__":main()
