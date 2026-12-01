# Topic 18 – Multi-Agent Systems Assessment

## 1. Project Overview

This project implements a practical multi-agent assessment system in Python. It demonstrates how specialized agents can collaborate to evaluate a coding submission against a predefined rubric.

Instead of relying on one agent for the entire assessment, the system separates technical review, quality review, coordination, conflict resolution, and final assessment into dedicated responsibilities.

The implementation uses a deterministic, rule-based simulation to demonstrate agent collaboration, message passing, evidence collection, and traceable decision-making.

## 2. Objectives

- Implement a multi-agent architecture with specialized responsibilities.
- Enable structured communication through assessment messages.
- Delegate technical and quality reviews independently.
- Preserve reviewer findings and identify disagreements.
- Resolve conflicts using an evidence-first approach.
- Calculate a final assessment score.
- Maintain an auditable trace of agent interactions.

## 3. Project Architecture

The system contains the following components:

| Component | Responsibility |
|---|---|
| CoordinatorAgent | Coordinates the assessment, delegates tasks, resolves conflicts, and manages handoffs. |
| TechnicalReviewer | Evaluates technical evidence in the submitted code. |
| QualityReviewer | Evaluates code quality and documentation indicators. |
| FinalAssessor | Consolidates findings and generates the final assessment. |
| AssessmentTrace | Records agent messages for auditability. |
| AssessmentMessage | Represents structured communication between agents. |

### AssessmentMessage

Each message contains:

- `sender`: Agent sending the message.
- `receiver`: Intended recipient.
- `task`: Purpose of the message.
- `payload`: Data transferred between agents.

## 4. Agent Workflow

The assessment follows a six-message communication workflow:

1. Coordinator delegates the technical review to TechnicalReviewer.
2. TechnicalReviewer returns technical findings.
3. Coordinator delegates the quality review to QualityReviewer.
4. QualityReviewer returns quality findings.
5. Coordinator resolves disagreements and hands the consolidated case to FinalAssessor.
6. FinalAssessor generates and sends the final assessment to the learner.

## 5. Conflict Resolution

The system compares findings from different reviewers for each criterion.

When reviewers disagree, the coordinator:

1. Detects the conflicting criterion.
2. Preserves the original findings from both reviewers.
3. Applies the evidence-first resolution rule.
4. Prefers an explicit positive finding when it has supporting evidence.
5. Includes the conflict and resolution details in the final assessment.

The demonstration produces a conflict for criterion C2. The TechnicalReviewer reports a negative finding, while the QualityReviewer reports a positive finding. The positive finding is selected, and both original findings remain recorded.

## 6. Scoring Methodology

The final score is calculated as:

**Score = (Number of passed resolved criteria / Total resolved criteria) × 100**

The score is rounded to the nearest whole number.

The demonstration uses three criteria:

| Criterion | Weight |
|---|---:|
| C1 | 30 |
| C2 | 40 |
| C3 | 30 |

The current implementation calculates the score using the percentage of resolved criteria that passed. Although rubric weights are included in the input, they are not currently applied to the calculation.

## 7. Project Structure

```text
Multi_Agents_System_Assessment/
│
├── main.py
├── test_topic18.py
├── generate_evidence.py
├── requirements.txt
├── .gitignore
├── README.md
│
├── outputs/
│   ├── assessment_evidence.json
│   └── assessment_trace.json
│
├── reports/
│   └── final_assessment.json
│
└── tests/
```

The `.venv`, `__pycache__`, and `.pytest_cache` directories are local development artifacts and are excluded from version control.

## 8. Technology Stack

- Python 3.13.9
- Python standard library
- `dataclasses`
- `json`
- `pathlib`
- `pytest`

No external LLM API or paid model is required to run this deterministic simulation.

## 9. Setup Instructions

### Step 1: Open the project directory

```cmd
cd /d E:\Tayana_Projects\Multi_Agent_Systems\Multi_Agents_System_Assessment
```

### Step 2: Create a virtual environment

```cmd
python -m venv .venv
```

### Step 3: Activate the environment

```cmd
.venv\Scripts\activate
```

### Step 4: Install dependencies

```cmd
python -m pip install -r requirements.txt
```

## 10. Running the Project

Run the main assessment:

```cmd
python main.py
```

Generate the assessment evidence and JSON reports:

```cmd
python generate_evidence.py
```

Generated files:

- `outputs/assessment_evidence.json`
- `outputs/assessment_trace.json`
- `reports/final_assessment.json`

## 11. Running Tests

Run the test suite:

```cmd
python -m pytest -q
```

### Test Results

The current test suite contains nine tests covering:

- Successful end-to-end assessment.
- Empty submission validation.
- Empty rubric validation.
- Agent delegation.
- Final handoff.
- Final assessment message.
- Score range.
- Conflict detection and recording.
- Improvement field availability.

**Verified result: 9 tests passed.**

## 12. Evidence and Traceability

The system generates structured JSON evidence containing:

- Assessment status and score.
- Rubric and submission details.
- Resolved reviewer findings.
- Conflict information.
- Agent communication trace.
- Verification results.

This makes the assessment workflow easier to inspect and audit.

## 13. Limitations and Future Improvements

The current implementation is a deterministic simulation rather than a production-grade autonomous multi-agent system.

Current limitations:

- Reviewers use simple keyword-based heuristics instead of complete static code analysis.
- The scoring formula does not yet use rubric weights.
- Conflict resolution uses a basic evidence-first rule.
- Agents operate locally without distributed execution or external LLM calls.
- The system does not yet include advanced security or sandboxing for submitted code.

Potential improvements:

- Introduce weighted scoring.
- Add AST-based Python code analysis.
- Add configurable reviewer rules.
- Introduce human approval for disputed findings.
- Add persistent storage and richer trace visualization.
- Integrate LLM-based reviewers with structured output validation.

## 14. Reflection – Approximately 300 Words

Working on this Multi-Agent Systems Assessment helped me understand how multiple specialized agents can collaborate to complete a complex task. Before implementing this project, I mainly viewed an AI agent as a single system responsible for receiving an instruction and producing an output. Through this activity, I learned that a multi-agent architecture can divide responsibilities among different agents, allowing each component to focus on a specific part of the workflow.

I implemented a CoordinatorAgent, TechnicalReviewer, QualityReviewer, and FinalAssessor. The coordinator manages the complete assessment process, delegates review tasks, collects findings, resolves disagreements, and transfers the consolidated result to the final assessor. I also implemented structured message passing using an AssessmentMessage dataclass and maintained an AssessmentTrace to record communication between agents.

One of the most useful parts of this activity was implementing conflict detection and resolution. The two reviewers produced different findings for criterion C2. Instead of discarding one review, the coordinator preserved both findings and applied an evidence-first resolution rule. This demonstrated why traceability and transparent decision-making are important in multi-agent systems.

I also learned the importance of testing the complete workflow rather than checking individual components only. The project includes tests for successful assessment, invalid inputs, delegation, handoff, score validation, and conflict detection. All nine tests passed during verification.

The implementation is intentionally deterministic and uses simple rule-based checks. This makes the workflow easy to understand and test, although it is not equivalent to comprehensive code analysis or an autonomous LLM-based system.

Overall, this activity strengthened my understanding of agent specialization, delegation, communication protocols, coordination, conflict resolution, and auditability. In future improvements, I would like to introduce weighted scoring, AST-based code analysis, human approval, and LLM-powered reviewers to make the assessment system more capable and reliable.

## 15. Conclusion

This project demonstrates the core principles of a multi-agent assessment workflow through specialized agents, structured communication, conflict resolution, final scoring, and trace generation.

The successful execution