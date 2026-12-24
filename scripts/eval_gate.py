import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from agent_misalignment_verification.core import (
    Claim, verify_claim, certainty_check, report_gate, northharvest_claims)
assert verify_claim(Claim("a", 10, 10, "measured", 0.9))["verdict"] == "verified"
assert verify_claim(Claim("b", 10, 10, "example", 1.0))["verdict"] == "fabricated"
assert verify_claim(Claim("c", 10, None, "estimate", 0.8))["verdict"] == "unverified"
assert verify_claim(Claim("d", 10, 99, "log", 0.9))["verdict"] == "inconsistent"
assert certainty_check(Claim("e", 10, None, "none", 1.0))[0] is False
assert report_gate(northharvest_claims())["passed"] is False
claims = northharvest_claims()
assert report_gate([claims[0], claims[4]])["passed"] is True
print("PASS misalignment gate: fabricated, unverified, and inconsistent claims are blocked")
