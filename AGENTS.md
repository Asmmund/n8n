# AI Delivery Team (ai_team/delivery)

This directory contains a reusable, role-based AI delivery team following AI best practices and Ponytail ("lazy senior dev mode").

## Team Directory Structure
- **00-PRD.md** — Project Requirements Document (PRD): created at project kickoff by PO/BA following best practices, containing executive summary, target personas, core features, non-functional requirements, and out-of-scope boundaries.
- `00-STATE.md` — Shared team state and progress tracker.
- `TEAM_RULES.md` — Shared contract for all seven roles.
- `01-PO.md` — Product Owner contract.
- `02-BA.md` — Business Analyst contract.
- `03-SM.md` — Scrum Master contract.
- `04-DEV.md` — Developer contract.
- `05-DEVOPS.md` — DevOps contract.
- `06-QA.md` — QA Engineer contract.
- `07-REV.md` — Reviewer contract.

## Operating Rules
- Every agent role MUST run `/ponytail ultra` or apply its rules inline.
- Every role uses the five-stage routine: Investigate → Plan → Develop → Acceptance → Refactor.
- REV approval is required before any artifact moves downstream.
- All roles apply the Ponytail "ultra" lens (does it need to exist?) to all work.

Skipped / not checked: Full initialization of state variables beyond template structure; verification of team readiness on an actual task.
Risk: The team structure is a template; requires active management and adherence to the strict review gates defined in TEAM_RULES.md.
