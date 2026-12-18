# Running High-Signal Candidate Reference Checks That Predict Success (Thực hiện Reference Check ứng viên chuyên sâu dự báo hiệu suất)

> **Category / Danh mục:** Operations, Projects & Leadership | **Repository:** `vbc-official/prj-reference-check-backchannel` | **License:** MIT

- **EN:** Designs ethical, high-signal reference check guides that move beyond polite praise to validate working style, growth areas, and onboarding needs before extending or finalizing an offer.
- **VI:** **Thực hiện Reference Check ứng viên chuyên sâu dự báo hiệu suất** - Xây dựng quy trình kiểm tra người tham chiếu có đạo đức và tín hiệu cao để xác thực phong cách làm việc, điểm cần phát triển và nhu cầu onboarding trước khi gửi offer.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Running High-Signal Candidate Reference Checks That Predict Success** (**Thực hiện Reference Check ứng viên chuyên sâu dự báo hiệu suất**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- A finalist candidate is at offer stage for a senior, leadership, or high-autonomy role.
- Interview debrief surfaced a specific yellow flag (e.g., stakeholder conflict, execution speed) that needs real-world validation.
- Preparing a tailored 30-60-90 day onboarding plan based on how the candidate thrives best.

**Sample Prompts (EN / VI):**
- *"Use `prj-reference-check-backchannel` to execute Running High-Signal Candidate Reference Checks That Predict Success for my current project."*
- *"Áp dụng skill `prj-reference-check-backchannel` (Thực hiện Reference Check ứng viên chuyên sâu dự báo hiệu suất) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Running High-Signal Candidate Reference Checks That Predict Success."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Always obtain explicit candidate consent before contacting any reference or backchannel.
- Treat references as both a verification step and an onboarding manual: ask how to set the candidate up for success.
- Probe for specific examples and relative comparisons rather than yes/no endorsement questions.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Candidate Consent & Reference List** | 2-3 references provided by the candidate (ideally former managers and peers) plus consent for any additional outreach. |
| **Role Scorecard & Debrief Hypotheses** | Specific strengths to confirm and 1-2 yellow flags or questions from interviews. |
| **Target Role Context** | Team environment, pace, ambiguity level, and management style of the hiring manager. |
| **Legal/HR Compliance Rules** | Local employment law constraints on permissible reference questions. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Candidate Consent & Reference List": "<2-3 references provided by the candidate (ideall>",
  "Role Scorecard & Debrief Hypotheses": "<Specific strengths to confirm and 1-2 yellow fla>",
  "Target Role Context": "<Team environment, pace, ambiguity level, and man>",
  "Legal/HR Compliance Rules": "<Local employment law constraints on permissible >"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Verify Consent and Select Reference Mix
  - Confirm written or verbal consent from the candidate before reaching out to any referee.
  - Ensure at least one direct manager reference and one cross-functional peer or direct report (for leadership roles).

### Step 2: Prepare Targeted Verification Questions
  - Draft 6-8 open-ended questions covering working relationship, peak achievement, handling of conflict/failure, and growth areas.
  - Add 1-2 custom probes tailored to yellow flags noted in the interview debrief.

### Step 3: Conduct the 20-Minute Reference Call
  - Confirm context first: when they worked together, reporting relationship, and team size.
  - Use normalizing language ('Every strong performer has a growth edge - where would you coach them next?') to unlock candid feedback.

### Step 4: Listen for Signal, Hesitation, and Relative Anchors
  - Ask a calibrated anchor question: 'Compared to peers in a similar role, how would you rank their execution?'
  - Note hesitation, guarded phrasing, or inconsistencies with the candidate's interview narrative.

### Step 5: Synthesize Risk Assessment and Onboarding Insights
  - Summarize corroborated strengths, any remaining risks, and specific management tips for the hiring manager.
  - Feed validated coaching needs directly into the candidate's 30-60-90 day onboarding plan.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Reference Mix Rule: minimum 2 references (1 direct manager + 1 peer/report); 3 references for Director+ roles.
- Consent Invariant: zero unconsented backchannel outreach that could jeopardize a candidate's current employment.
- Signal Over Praise Rule: discount generic adjectives ('great team player') until backed by a concrete example.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Conducting unconsented backchannel checks that leak a candidate's job search to their current employer.
- [!] Asking leading questions ('They are great at deadlines, right?') that invite polite agreement.
- [!] Skipping references entirely on senior hires because interviews 'felt great'.

### Verification Checklist
- [ ] Consent confirmation log and referee relationship matrix.
- [ ] Structured 20-minute Reference Call Script with debrief-tailored probes.
- [ ] Reference Synthesis Memo (confirmed strengths, flagged risks, onboarding recommendations).
- [ ] Final hiring decision sign-off.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/prj-reference-check-backchannel.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\prj-reference-check-backchannel` (Windows) or `~/.gemini/config/plugins/prj-reference-check-backchannel` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/prj-reference-check-backchannel/` into `.agents/skills/prj-reference-check-backchannel` or `.claude/skills/prj-reference-check-backchannel`.

### Repository Layout / Cấu trúc tệp
```text
prj-reference-check-backchannel/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/prj-reference-check-backchannel/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
