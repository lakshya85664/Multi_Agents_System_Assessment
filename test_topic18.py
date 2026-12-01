
import unittest

from main import (
    AssessmentTrace,
    CoordinatorAgent,
)


class TestTopic18Assessment(unittest.TestCase):

    def setUp(self):
        self.trace = AssessmentTrace()
        self.coordinator = CoordinatorAgent(self.trace)

        self.rubric = [
            {"id": "C1", "weight": 30},
            {"id": "C2", "weight": 40},
            {"id": "C3", "weight": 30}
        ]

        self.submission = (
            "def calculate_total(items):\n"
            "    # Documentation string\n"
            "    try:\n"
            "        return sum(items)\n"
            "    except TypeError:\n"
            "        return 0\n"
        )

    def test_valid_end_to_end_assessment(self):
        report = self.coordinator.assess(
            self.submission,
            self.rubric
        )

        self.assertEqual(report["status"], "completed")
        self.assertEqual(report["score"], 100)
        self.assertEqual(len(report["resolved_findings"]), 3)

    def test_empty_submission_validation(self):
        with self.assertRaises(ValueError):
            self.coordinator.assess("", self.rubric)

    def test_empty_rubric_validation(self):
        with self.assertRaises(ValueError):
            self.coordinator.assess(self.submission, [])

    def test_delegation_messages(self):
        self.coordinator.assess(self.submission, self.rubric)

        tasks = [message.task for message in self.trace.messages]

        self.assertIn("delegate_technical_review", tasks)
        self.assertIn("delegate_quality_review", tasks)

    def test_handoff_message(self):
        self.coordinator.assess(self.submission, self.rubric)

        tasks = [message.task for message in self.trace.messages]

        self.assertIn("handoff_resolved_case", tasks)
        self.assertEqual(len(self.trace.messages), 6)

    def test_final_assessment_message(self):
        self.coordinator.assess(self.submission, self.rubric)

        final_message = self.trace.messages[-1]

        self.assertEqual(final_message.sender, "FinalAssessor")
        self.assertEqual(final_message.receiver, "Learner")
        self.assertEqual(final_message.task, "final_assessment")

    def test_score_is_within_valid_range(self):
        report = self.coordinator.assess(
            self.submission,
            self.rubric
        )

        self.assertGreaterEqual(report["score"], 0)
        self.assertLessEqual(report["score"], 100)

    def test_conflict_is_detected_and_recorded(self):
        report = self.coordinator.assess(
            self.submission,
            self.rubric
        )

        self.assertGreaterEqual(len(report["conflicts"]), 1)

        conflict = report["conflicts"][0]

        self.assertEqual(conflict["criterion"], "C2")
        self.assertIn("rule", conflict)
        self.assertEqual(len(conflict["findings"]), 2)

    def test_improvement_actions_field_exists(self):
        report = self.coordinator.assess(
            self.submission,
            self.rubric
        )

        self.assertIn("improvements", report)
        self.assertIsInstance(report["improvements"], list)


if __name__ == "__main__":
    unittest.main()
