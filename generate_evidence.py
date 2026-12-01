
import json
from pathlib import Path

from main import AssessmentTrace, CoordinatorAgent


def generate_evidence():

    project_dir = Path(__file__).resolve().parent
    outputs_dir = project_dir / "outputs"
    reports_dir = project_dir / "reports"

    outputs_dir.mkdir(exist_ok=True)
    reports_dir.mkdir(exist_ok=True)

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

    report = coordinator.assess(submission, rubric)

    evidence = {
        "project": "Topic 18 - Multi-Agent Systems Assessment",
        "execution_mode": "Local deterministic simulation",
        "rubric": rubric,
        "submission": submission,
        "final_assessment": report,
        "trace": trace.to_dict(),
        "verification": {
            "assessment_completed": report["status"] == "completed",
            "score_in_valid_range": (
                0 <= report["score"] <= 100
            ),
            "six_message_workflow": len(trace.messages) == 6,
            "conflicts_detected": len(report["conflicts"]) > 0,
            "final_handoff_recorded": any(
                message.task == "handoff_resolved_case"
                for message in trace.messages
            )
        }
    }

    evidence_path = outputs_dir / "assessment_evidence.json"
    trace_path = outputs_dir / "assessment_trace.json"
    report_path = reports_dir / "final_assessment.json"

    with evidence_path.open("w", encoding="utf-8") as file:
        json.dump(evidence, file, indent=4)

    with trace_path.open("w", encoding="utf-8") as file:
        json.dump(trace.to_dict(), file, indent=4)

    with report_path.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print("\n" + "=" * 60)
    print("TOPIC 18 - EVIDENCE GENERATION COMPLETE")
    print("=" * 60)

    print("Assessment status:", report["status"])
    print("Final score:", report["score"])
    print("Messages recorded:", len(trace.messages))
    print("Conflicts detected:", len(report["conflicts"]))
    print("Improvements:", len(report["improvements"]))

    print("\nGenerated files:")
    print(evidence_path)
    print(trace_path)
    print(report_path)

    print("\nVerification:")
    for check, passed in evidence["verification"].items():
        print(f"{check}: {'PASS' if passed else 'FAIL'}")


if __name__ == "__main__":
    generate_evidence()
