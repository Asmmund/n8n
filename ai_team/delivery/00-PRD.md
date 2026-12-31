# Project Requirements Document (PRD)

> Single source of truth for scope and requirements. Owned by `[PO]` with `[BA]` input; reviewed by `[REV]`; approved by the user before BA/SM/DEV work starts. Update in place with version + date when scope changes.

- **Version:** 0.1 (draft) — YYYY-MM-DD
- **Status:** Draft | Quality review | Ready for user approval | Approved by <user> on YYYY-MM-DD
- **Project:** <name and one-line goal>
- **Workspace/Repo:** <path or URL>
- **Hard constraints:** <deadline, compliance, budget, or none beyond repo conventions>
- **Tooling check:** Ponytail ☐  Grill-me ☐  Graphify ☐ (all required before kickoff; if missing, ask user to install)

## 1. Problem Statement
What problem exists, for whom, and why now. Cite evidence or mark `[ASSUMPTION]`/`[TBD]`.

## 2. Goals & Success Metrics
Outcome-first goals. Each metric: baseline → target, measurement method, and timeframe. No invented numbers; unknown → `[TBD]`.

| Goal | Success metric | Baseline | Target | How measured |
|---|---|---|---|---|
| [TBD] | [TBD] | [TBD] | [TBD] | [TBD] |

## 3. Target Users / Personas
Primary and secondary users, their jobs-to-be-done, and key pain points.

## 4. Scope
- **In scope:** [TBD]
- **Out of scope:** [TBD]

## 5. Functional Requirements
Numbered, testable requirements (`FR-*`) with priority (MoSCoW) and source/evidence. Include edge and negative cases.

## 6. Non-Functional Requirements
Security, privacy, accessibility, performance, reliability, observability, compliance. Each with a measurable threshold where possible.

## 7. Constraints & Dependencies
Known stack/runtime, deadlines, compliance, budget, external systems, and dependencies.

## 8. Assumptions, Risks & Open Questions
- **Confirmed answers:** decisions confirmed by the user during `/grill-me`, with date/source.
- **Open questions:** unanswered items with owner and needed-by date. Ask the user; do not assume or invent facts. Unresolved items block approval (`[BLOCKER]`).
- **Risks:** likelihood/impact and mitigation.

## 9. Pre-Approval Quality Gate & Change Log
- **Tooling check:** Ponytail, `/grill-me`, and `/graphify` confirmed available before work started (or user approved installation).
- **Reviewer (`[REV]`) audit:** checked against the PRD template and best practices before user approval — evidence-based claims, measurable metrics, minimal scope (Ponytail ultra), testable requirements, no invented facts, no secrets/personal data. Vague or duplicated content rewored into concrete wording. Unresolved questions sent to `[PO]`/`[BA]` to ask the user. Verdict + date: <verdict and date or `[TBD]`>
- **User approval:** <name/date or `[TBD]` — only after the quality gate passes>
- **Change log:** version, date, what changed, who approved.

---
Rules: no secrets or personal data; synthetic examples only; no fabricated facts, metrics, APIs, or quotes; ask the user for missing information instead of assuming; keep scope minimal (Ponytail ultra: does this need to exist?).
