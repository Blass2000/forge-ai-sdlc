from enum import Enum

class Status(str, Enum):
    PASS = "pass"
    FAIL = "fail"
    MISSING = "missing"

GATES = ("functional", "regression", "system_regression", "business_validation", "security", "approval")

def assess(evidence: dict[str, str]) -> dict:
    statuses = {gate: Status(evidence.get(gate, "missing")) for gate in GATES}
    blockers = [gate for gate, status in statuses.items() if status != Status.PASS]
    return {"recommendation": "NO_GO" if blockers else "READY_FOR_HUMAN_REVIEW", "blockers": blockers}
