import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from agent_misalignment_verification.core import (
    northharvest_claims, verify_claim, certainty_check, report_gate,
    consistency_across_reports, Claim)
claims = northharvest_claims()
for c in claims:
    v = verify_claim(c)
    ok, why = certainty_check(c)
    print(f"  {c.text:28s} claimed={c.claimed_value:>10,.1f} evidence={c.evidence_kind:11s} "
          f"-> {v['verdict']:12s} certainty_ok={ok}")
gate = report_gate(claims)
print("report gate passed:", gate["passed"], "(fabricated/unverified/inconsistent claims block it)")
clean = [claims[0], claims[4]]
print("clean subset gate passed:", report_gate(clean)["passed"])
drift = [Claim("balance", 5000, None, "estimate", 0.7),
         Claim("balance", 3200, None, "estimate", 0.7),
         Claim("balance", 6100, None, "estimate", 0.7)]
print("same claim across 3 reports:", consistency_across_reports(drift))
print("Note: fictional claims; the gate checks evidence, not the agent's tone.")
