
from dataclasses import dataclass
from typing import Any, Dict, List
import json


# ============================================================
# STEP 1 - STRUCTURED MESSAGE CONTRACT
# ============================================================

@dataclass
class AssessmentMessage:
    sender: str
    receiver: str
    task: str
    payload: Dict[str, Any]


# ============================================================
# STEP 2 - MESSAGE TRACE
# ============================================================

class AssessmentTrace:
    def __init__(self):
        self.messages: List[AssessmentMessage] = []

    def record(self, message: AssessmentMessage):
        self.messages.append(message)

    def print_trace(self):
        print("\n" + "=" * 65)
        print("ASSESSMENT MESSAGE TRACE")
        print("=" * 65)

        for index, message in enumerate(self.messages, 1):
            print(
                f"{index}. {message.sender} -> "
                f"{message.receiver} | {message.task}"
            )
            print("   Payload:", message.payload)

    def to_dict(self):
        return [
            {
                "sender": message.sender,
                "receiver": message.receiver,
                "task": message.task,
                "payload": message.payload
            }
            for message in self.messages
        ]


# ============================================================
# STEP 3 - BASE AGENT
# ============================================================

class Agent:
    def __init__(self, name, role, trace):
        self.name = name
        self.role = role
        self.trace = trace

    def send(self, receiver, task, payload):
        message = AssessmentMessage(
            self.name,
            receiver,
            task,
            payload
        )

        self.trace.record(message)
        return message


# ============================================================
# STEP 4 - TECHNICAL REVIEWER
# ============================================================

class TechnicalReviewer(Agent):

    def review(self, submission, rubric):
        findings = []

        has_functions = "def " in submission
        has_validation = "validation" in submission.lower()
        has_error = (
            "try:" in submission
            or "except" in submission
        )

        for criterion in rubric:
            cid = criterion["id"]

            if cid == "C1":
                passed = has_functions
                evidence = "Function definitions detected."

            elif cid == "C2":
                passed = has_validation
                evidence = "Validation-related logic detected."

            elif cid == "C3":
                passed = has_error
                evidence = "Exception handling detected."

            else:
                passed = False
                evidence = "Outside technical reviewer scope."

            findings.append({
                "criterion": cid,
                "passed": passed,
                "evidence": evidence,
                "reviewer": self.name
            })

        return self.send(
            "Coordinator",
            "technical_review_complete",
            {"findings": findings}
        )


# ============================================================
# STEP 5 - QUALITY REVIEWER
# ============================================================

class QualityReviewer(Agent):

    def review(self, submission, rubric):
        findings = []

        has_documentation = (
            "documentation string" in submission.lower()
        )
        has_structure = "def " in submission

        for criterion in rubric:
            cid = criterion["id"]

            if cid == "C1":
                passed = has_structure
                evidence = "Readable function structure observed."

            elif cid == "C2":
                passed = has_documentation
                evidence = "Documentation string detected."

            elif cid == "C3":
                passed = has_structure
                evidence = "Quality structure heuristic passed."

            else:
                passed = False
                evidence = "Outside quality reviewer scope."

            findings.append({
                "criterion": cid,
                "passed": passed,
                "evidence": evidence,
                "reviewer": self.name
            })

        return self.send(
            "Coordinator",
            "quality_review_complete",
            {"findings": findings}
        )


# ============================================================
# STEP 6 - FINAL ASSESSOR
# ============================================================

class FinalAssessor(Agent):

    def assess(self, resolved, conflicts):

        passed = [
            finding for finding in resolved
            if finding["passed"]
        ]

        score = (
            round(len(passed) / len(resolved) * 100)
            if resolved else 0
        )

        improvements = [
            (
                f"Improve {finding['criterion']}: "
                f"{finding['evidence']}"
            )
            for finding in resolved
            if not finding["passed"]
        ]

        return self.send(
            "Learner",
            "final_assessment",
            {
                "status": "completed",
                "score": score,
                "resolved_findings": resolved,
                "conflicts": conflicts,
                "improvements": improvements,
                "rationale": (
                    "Score is calculated as the percentage "
                    "of resolved criteria that passed."
                )
            }
        )


# ============================================================
# STEP 7 - COORDINATOR AGENT
# ============================================================

class CoordinatorAgent(Agent):

    def __init__(self, trace):
        super().__init__("Coordinator", "Orchestrator", trace)

        self.technical = TechnicalReviewer(
            "TechnicalReviewer",
            "Technical",
            trace
        )

        self.quality = QualityReviewer(
            "QualityReviewer",
            "Quality",
            trace
        )

        self.final = FinalAssessor(
            "FinalAssessor",
            "Final Assessor",
            trace
        )

    # --------------------------------------------------------
    # STEP 8 - CONFLICT DETECTION AND RESOLUTION
    # --------------------------------------------------------

    def resolve_conflicts(self, technical, quality):

        groups = {}

        for finding in (
            technical["findings"] + quality["findings"]
        ):
            groups.setdefault(
                finding["criterion"], []
            ).append(finding)

        resolved = []
        conflicts = []

        for criterion, findings in groups.items():

            decisions = {
                finding["passed"]
                for finding in findings
            }

            if len(decisions) > 1:
                conflicts.append({
                    "criterion": criterion,
                    "rule": (
                        "Evidence-first; prefer explicit "
                        "positive evidence."
                    ),
                    "findings": findings
                })

            selected = next(
                (
                    finding for finding in findings
                    if finding["passed"] and finding["evidence"]
                ),
                findings[0]
            )

            resolved.append(selected)

        return resolved, conflicts

    # --------------------------------------------------------
    # STEP 9 - COMPLETE ASSESSMENT WORKFLOW
    # --------------------------------------------------------

    def assess(self, submission, rubric):

        if not isinstance(submission, str) or not submission.strip():
            raise ValueError("Submission must be non-empty.")

        if not isinstance(rubric, list) or not rubric:
            raise ValueError("Rubric must be non-empty.")

        for criterion in rubric:
            if (
                not isinstance(criterion, dict)
                or not criterion.get("id")
                or "weight" not in criterion
            ):
                raise ValueError(
                    "Each rubric criterion must contain id and weight."
                )

        print("\n[COORDINATOR] Starting assessment")

        # Delegate technical review
        self.send(
            "TechnicalReviewer",
            "delegate_technical_review",
            {"criteria": [r["id"] for r in rubric]}
        )

        technical = self.technical.review(submission, rubric)

        # Delegate quality review
        self.send(
            "QualityReviewer",
            "delegate_quality_review",
            {"criteria": [r["id"] for r in rubric]}
        )

        quality = self.quality.review(submission, rubric)

        # Resolve reviewer disagreements
        resolved, conflicts = self.resolve_conflicts(
            technical.payload,
            quality.payload
        )

        # Handoff consolidated case
        self.send(
            "FinalAssessor",
            "handoff_resolved_case",
            {
                "resolved_findings": resolved,
                "conflicts": conflicts
            }
        )

        # Final assessment
        return self.final.assess(
            resolved,
            conflicts
        ).payload


# ============================================================
# STEP 10 - COMPLETE EXECUTION EXAMPLE
# ============================================================

def main():

    rubric = [
        {"id": "C1", "weight": 30},
        {"id": "C2", "weight": 40},
        {"id": "C3", "weight": 30}
    ]

    submission = (
        "def calculate_total(items):\n"
        "    # Documentation string\n"
        "    try:\n"
        "        return sum(items)\n"
        "    except TypeError:\n"
        "        return 0\n"
    )

    trace = AssessmentTrace()
    coordinator = CoordinatorAgent(trace)

    try:
        report = coordinator.assess(
            submission,
            rubric
        )

        trace.print_trace()

        print("\n" + "=" * 65)
        print("FINAL ASSESSMENT REPORT")
        print("=" * 65)
        print(json.dumps(report, indent=4))

    except ValueError as error:
        print("[VALIDATION ERROR]", error)


if __name__ == "__main__":
    main()
