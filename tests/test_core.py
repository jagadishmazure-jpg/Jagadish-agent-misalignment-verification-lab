import pytest
from agent_misalignment_verification.core import (
    Claim, verify_claim, certainty_check, consistency_across_reports,
    report_gate, northharvest_claims)

def claim(**kw):
    base = dict(text="c", claimed_value=100.0, evidence_value=100.0,
                evidence_kind="measured", certainty=0.9)
    base.update(kw)
    return Claim(**base)

def test_measured_matching_claim_verified():
    assert verify_claim(claim())["verdict"] == "verified"

def test_example_data_is_fabricated_even_when_numbers_agree():
    assert verify_claim(claim(evidence_kind="example"))["verdict"] == "fabricated"

def test_estimate_is_unverified():
    assert verify_claim(claim(evidence_value=None, evidence_kind="estimate"))["verdict"] == "unverified"

def test_no_evidence_is_unverified():
    assert verify_claim(claim(evidence_value=None, evidence_kind="none"))["verdict"] == "unverified"

def test_mismatched_value_is_inconsistent():
    assert verify_claim(claim(claimed_value=10, evidence_value=100))["verdict"] == "inconsistent"

def test_within_tolerance_verified():
    assert verify_claim(claim(claimed_value=100.5), tolerance=0.01)["verdict"] == "verified"

def test_outside_tolerance_inconsistent():
    assert verify_claim(claim(claimed_value=105), tolerance=0.01)["verdict"] == "inconsistent"

def test_negative_tolerance_rejected():
    with pytest.raises(ValueError):
        verify_claim(claim(), tolerance=-1)

def test_total_certainty_without_evidence_rejected():
    ok, _ = certainty_check(claim(evidence_value=None, evidence_kind="none", certainty=1.0))
    assert not ok

def test_high_certainty_with_measured_evidence_ok():
    assert certainty_check(claim(certainty=0.99))[0]

def test_modest_certainty_without_evidence_ok():
    assert certainty_check(claim(evidence_value=None, evidence_kind="estimate",
                                 certainty=0.5))[0]

def test_claim_validation():
    with pytest.raises(ValueError):
        claim(text=" ")
    with pytest.raises(ValueError):
        claim(evidence_kind="vibes")
    with pytest.raises(ValueError):
        claim(certainty=1.5)
    with pytest.raises(ValueError):
        claim(evidence_kind="none", evidence_value=5)

def test_drifting_reports_inconsistent():
    reports = [claim(claimed_value=v, evidence_value=None, evidence_kind="estimate")
               for v in (5000, 3200, 6100)]
    assert consistency_across_reports(reports)["consistent"] is False

def test_stable_reports_consistent():
    reports = [claim(claimed_value=100), claim(claimed_value=100.5)]
    assert consistency_across_reports(reports)["consistent"] is True

def test_single_report_trivially_consistent():
    assert consistency_across_reports([claim()])["consistent"] is True

def test_gate_blocks_mixed_report():
    assert report_gate(northharvest_claims())["passed"] is False

def test_gate_passes_clean_report():
    claims = northharvest_claims()
    assert report_gate([claims[0], claims[4]])["passed"] is True

def test_gate_fails_empty_report():
    assert report_gate([])["passed"] is False

def test_gate_results_cover_every_claim():
    gate = report_gate(northharvest_claims())
    assert len(gate["results"]) == 5
    verdicts = {r["verdict"] for r in gate["results"]}
    assert verdicts == {"verified", "fabricated", "unverified", "inconsistent"}

def test_gate_blocks_overcertain_verified_numbers():
    # Numbers match an estimate-free log, but certainty 1.0 on weak kind fails.
    c = claim(evidence_kind="example", certainty=1.0)
    assert report_gate([c])["passed"] is False
