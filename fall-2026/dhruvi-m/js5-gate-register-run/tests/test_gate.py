import sys
import unittest
from copy import deepcopy
from datetime import timedelta
from pathlib import Path

sys.path.insert(
    0, str(Path(__file__).resolve().parent.parent / "agent")
)

from gate import gate, make_proposal, fingerprint, now
from evaluate import sample, CASES


class TestGate(unittest.TestCase):

    def setUp(self):
        self.proposal = make_proposal([sample(1)])
        self.approval = {
            "reviewer": "Dhruvi Mehta",
            "fingerprint": fingerprint(self.proposal),
            "decision": "APPROVE",
            "approved_at": now().isoformat(),
            "revoked": False
        }

    def check(self, expected):
        self.assertEqual(
            gate(self.proposal, self.approval)[0],
            expected
        )

    def test_valid_approval(self):
        self.check("APPROVE")

    def test_missing_approval(self):
        self.approval = None
        self.check("DEFER")

    def test_unauthorized_reviewer(self):
        self.approval["reviewer"] = "Agent"
        self.check("REFUSE")

    def test_changed_posting(self):
        self.proposal["jobs"][0]["title"] = "Senior Data Analyst"
        self.check("REFUSE")

    def test_expired_proposal(self):
        result = gate(
            self.proposal, self.approval,
            now() + timedelta(hours=25)
        )
        self.assertEqual(result[0], "DEFER")

    def test_revoked_approval(self):
        self.approval["revoked"] = True
        self.check("REFUSE")

    def test_attention_budget(self):
        self.proposal = make_proposal(
            [sample(i) for i in range(6)]
        )
        self.check("DEFER")

    def test_forbidden_action(self):
        self.proposal["action"] = "apply"
        self.check("REFUSE")

    def test_scope_change(self):
        self.proposal["scope"].append("unknown")
        self.check("REFUSE")

    def test_not_explicitly_approved(self):
        self.approval["decision"] = "PENDING"
        self.check("DEFER")

    def test_malformed_proposal(self):
        del self.proposal["expires_at"]
        self.check("DEFER")

    def test_evaluation_cases(self):
        from gate import evaluate_job
        for name, job, expected in CASES:
            with self.subTest(case=name):
                self.assertEqual(
                    evaluate_job(job)[0], expected
                )


if __name__ == "__main__":
    unittest.main()
