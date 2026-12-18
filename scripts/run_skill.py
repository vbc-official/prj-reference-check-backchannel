#!/usr/bin/env python3
"""Python runner and input validator for prj-reference-check-backchannel."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "433",
  "slug": "prj-reference-check-backchannel",
  "title": "Running High-Signal Candidate Reference Checks That Predict Success",
  "description": "Designs ethical, high-signal reference check guides that move beyond polite praise to validate working style, growth areas, and onboarding needs before extending or finalizing an offer.",
  "category": "Operations, Projects & Leadership",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Candidate Consent & Reference List",
      "detail": "2-3 references provided by the candidate (ideally former managers and peers) plus consent for any additional outreach."
    },
    {
      "field": "Role Scorecard & Debrief Hypotheses",
      "detail": "Specific strengths to confirm and 1-2 yellow flags or questions from interviews."
    },
    {
      "field": "Target Role Context",
      "detail": "Team environment, pace, ambiguity level, and management style of the hiring manager."
    },
    {
      "field": "Legal/HR Compliance Rules",
      "detail": "Local employment law constraints on permissible reference questions."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Verify Consent and Select Reference Mix",
      "actions": [
        "Confirm written or verbal consent from the candidate before reaching out to any referee.",
        "Ensure at least one direct manager reference and one cross-functional peer or direct report (for leadership roles)."
      ]
    },
    {
      "stepTitle": "Prepare Targeted Verification Questions",
      "actions": [
        "Draft 6-8 open-ended questions covering working relationship, peak achievement, handling of conflict/failure, and growth areas.",
        "Add 1-2 custom probes tailored to yellow flags noted in the interview debrief."
      ]
    },
    {
      "stepTitle": "Conduct the 20-Minute Reference Call",
      "actions": [
        "Confirm context first: when they worked together, reporting relationship, and team size.",
        "Use normalizing language ('Every strong performer has a growth edge - where would you coach them next?') to unlock candid feedback."
      ]
    },
    {
      "stepTitle": "Listen for Signal, Hesitation, and Relative Anchors",
      "actions": [
        "Ask a calibrated anchor question: 'Compared to peers in a similar role, how would you rank their execution?'",
        "Note hesitation, guarded phrasing, or inconsistencies with the candidate's interview narrative."
      ]
    },
    {
      "stepTitle": "Synthesize Risk Assessment and Onboarding Insights",
      "actions": [
        "Summarize corroborated strengths, any remaining risks, and specific management tips for the hiring manager.",
        "Feed validated coaching needs directly into the candidate's 30-60-90 day onboarding plan."
      ]
    }
  ],
  "rules": [
    "Reference Mix Rule: minimum 2 references (1 direct manager + 1 peer/report); 3 references for Director+ roles.",
    "Consent Invariant: zero unconsented backchannel outreach that could jeopardize a candidate's current employment.",
    "Signal Over Praise Rule: discount generic adjectives ('great team player') until backed by a concrete example."
  ],
  "pitfalls": [
    "Conducting unconsented backchannel checks that leak a candidate's job search to their current employer.",
    "Asking leading questions ('They are great at deadlines, right?') that invite polite agreement.",
    "Skipping references entirely on senior hires because interviews 'felt great'."
  ],
  "checklist": [
    "Consent confirmation log and referee relationship matrix.",
    "Structured 20-minute Reference Call Script with debrief-tailored probes.",
    "Reference Synthesis Memo (confirmed strengths, flagged risks, onboarding recommendations).",
    "Final hiring decision sign-off."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
