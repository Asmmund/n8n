# AI Delivery Team (ai_team/delivery)

This workspace runs a reusable, role-based AI delivery team following AI best practices and Ponytail ("lazy senior dev mode"). The role contracts and rules are synced with https://github.com/Asmmund/ai_scrum.

## Team Directory Structure
- `00-PRD.md` — Project Requirements Document (PRD): created at project kickoff by PO/BA, quality-gated by REV, and approved by the user.
- `00-STATE.md` — Shared team state and progress tracker.
- `TEAM_RULES.md` — Shared contract for all seven roles.
- `01-PO.md` — Product Owner contract.
- `02-BA.md` — Business Analyst contract.
- `03-SM.md` — Scrum Master contract.
- `04-DEV.md` — Developer contract.
- `05-DEVOPS.md` — DevOps contract.
- `06-QA.md` — QA Engineer contract.
- `07-REV.md` — Reviewer contract.

## Pre-Flight Tool Check
- Before starting any team run, verify that **Ponytail**, **Grill-me** (`/grill-me`), and **Graphify** (`/graphify` and graphify tools) are installed and usable.
- If any is missing, STOP and ask the user whether to install it. Do not install silently and do not continue without the check.

## Starting a Fresh Process
- When the user calls "AI scrum", "AI scrum team", or "agents team", start a **new process/session** with fresh role agents and fresh state. Do not reuse idle agents or stale state from a prior run.
- Run the pre-flight tool check, initialize `00-STATE.md`, and begin at PO → REV PRD quality gate → user PRD approval → BA → SM → DEV → DEVOPS → QA → REV.

## PRD Quality Gate (before user approval)
1. PO uses `/grill-me` to interview the user and gather goals, users, scope, dependencies, constraints, risks, and success metrics; BA contributes testable requirements and data contracts. Use `/graphify` when the existing codebase/dependencies need mapping.
2. PO drafts `00-PRD.md`. Missing information is asked of the user, never assumed or invented.
3. Before user review, REV audits the PRD against `TEAM_RULES.md`, the `00-PRD.md` template, and the skills (Ponytail ultra scope, `/grill-me` for open questions, `/graphify` for code evidence). REV rewords vague, duplicated, or fluff content into concrete, testable wording and sends missing/invented claims back with a question.
4. Only after REV passes the quality gate does the user review and explicitly approve the PRD. Record the verdict, approval, and PRD version in `00-STATE.md`.

## Operating Rules
- Every agent role MUST run `/ponytail ultra` or apply its rules inline.
- Every role uses the five-stage routine: Investigate → Plan → Develop → Acceptance → Refactor.
- REV approval is required before any artifact moves downstream.
- Ask, don't assume: if information is not in the PRD or an approved upstream artifact, ask the user via `ask_user_question` or `/grill-me`.
- Use `/graphify` during investigation when code structure, callers, dependencies, or blast radius matter; use `/grill-me` when requirements or decisions are ambiguous.
- All roles apply the Ponytail "ultra" lens (does it need to exist?) to all work.
- Keep `ai_team/delivery/` in sync with the canonical contracts in Asmmund/ai_scrum.
