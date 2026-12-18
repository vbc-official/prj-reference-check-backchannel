#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function renderFullPlaybook(payload) {
  const val = validateInput(payload || {});
  const out = [
    `# Playbook: [${SKILL_SPEC.id}] ${SKILL_SPEC.title}`,
    `Ready: ${val.ready} (${val.readinessPercent}%)`,
    "",
    "## Steps",
  ];
  SKILL_SPEC.workflowSteps.forEach((s, i) => {
    out.push(`${i + 1}. ${s.stepTitle}`);
    s.actions.forEach((a) => out.push(`   - ${a}`));
  });
  out.push("", "## Rules");
  SKILL_SPEC.rules.forEach((r) => out.push(`- ${r}`));
  return out.join("\n");
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
