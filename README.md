# Jagadish-agent-misalignment-verification-lab

By Aventure Cloud

## Agent Misalignment: Claim-vs-Evidence Verification Gate

Agents can misunderstand, fabricate, and fail to deliver while sounding certain. This NorthHarvest gate checks every reported claim against measured evidence: example data presented as a result is fabricated, estimates are unverified, numbers that disagree with logs are inconsistent, and near-total certainty without measured evidence is rejected. A report passes only when every claim is verified. Test before report.

All data is fictional (NorthHarvest) and offline. Standard library only;
no keys, no live services, no live systems are contacted or probed.

## Run it

```bash
python3 scripts/demo.py
python3 scripts/eval_gate.py
uv run --with pytest python -m pytest -q
```

The demo prints the real behaviour of the code. The evaluation gate checks
that behaviour and prints PASS only when every check holds.

## Layout

- `agent_misalignment_verification/core.py` — the implementation
- `tests/test_core.py` — the test suite
- `scripts/demo.py` — runnable demonstration
- `scripts/eval_gate.py` — evaluation gate

## Honest limits

A deterministic check over supplied claim records. It cannot tell whether evidence itself was honestly produced; it enforces that claims and evidence agree and that certainty is proportionate. Reported fabrication patterns from public reporting are teaching inputs.
