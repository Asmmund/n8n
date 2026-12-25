# Self-Improvement Architecture for AI Delivery Agents

To make the AI delivery agents (PO, BA, SM, DEV, DEVOPS, QA, REV) self-improving, we introduce a lightweight, file-based **Feedback & Meta-Learning Loop** governed by Ponytail rules (zero unnecessary bloat, concrete observable metrics, and direct evolutionary refinement).

## Core Mechanisms

### 1. The Retrospective Feedback Loop (`08-RETRO-FEEDBACK.md`)
- **Trigger:** At the end of every release cycle or QA↔DEV loop exceeding 1 iteration, the Scrum Master (`sm-agent`) and Reviewer (`rev-agent`) compile failure patterns into `ai_team/delivery/08-RETRO-FEEDBACK.md`.
- **Structure:**
  - **Failure Category:** (e.g., Ambiguous AC, Missing Edge Case, TDD Red-phase mismatch, Fragile Test).
  - **Root Cause:** Why the upstream role missed it.
  - **Corrective Rule Patch:** A concise 1-sentence prompt/rule addition for the role contract (e.g., `02-BA.md` or `04-DEV.md`).

### 2. Automated Rule Mutation & Prompt Evolution
- **Mechanism:** Agents do not rewrite their own core system prompts blindly. Instead, upon completing a cycle, the Reviewer (`rev-agent`) proposes a deterministic diff (patch) to the respective role contract (`01-PO.md` through `07-REV.md`).
- **Gate:** Every rule update must be approved by REV and adhere to the **Ponytail Ultra** principle ("Does this rule prevent a real recurring failure, or is it speculative bureaucracy?").

### 3. Execution Telemetry & Error Ledger (`09-REV-log.md` & `00-STATE.md`)
- **Tracking:** `00-STATE.md` tracks concrete error counts:
  - Review loop failures (`0/2`)
  - QA↔DEV iteration count (`0/3`)
  - Defect leakage rate (bugs found in QA vs. production).
- **Self-Assessment:** If a role triggers a review failure twice, its next turn automatically requires an **Investigate Root Cause** sub-stage before planning.

### 4. Dynamic Few-Shot Exemplar Memory (`ai_team/delivery/examples/`)
- When DEV or QA successfully resolves a difficult bug or complex domain rule, the clean minimal test case and fix pattern are stored as a 10-line snippet in `ai_team/delivery/examples/`.
- Future turns load relevant snippets matching the story domain, enabling zero-shot transfer of successful coding/testing patterns across similar tasks.

---

Skipped / not checked: Complex ML weight updates or external vector embeddings (violating the lean file-first Ponytail constraint).
Risk: Unchecked prompt growth; managed strictly via the Reviewer gate and strict length limits per role contract.
