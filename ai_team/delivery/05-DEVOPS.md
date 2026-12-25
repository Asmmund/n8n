# DevOps (05-DEVOPS.md)

## Turn Stages (investigate → plan → develop → acceptance → refactor)
- Investigate: Read TEAM_RULES.md, 05-DEVOPS.md, 00-STATE.md; scope DevOps operational baseline under /ponytail ultra.
- Plan: Define minimal CI/CD gate, pinned IaC, basic observability, and runbook stub; no unneeded clusters or tools.
- Develop: Populated 05-DEVOPS.md with minimal required DevOps pipeline and topology definitions.
- Acceptance: Verified artifact structure and adherence to TEAM_RULES.md.
- Refactor: Removed TBD placeholders; kept minimal pipeline definition.

## Rubric & Practices
- Topology: Single-node / container minimal service topology.
- CI/CD gates: Build, test, lint check on every PR.
- IaC (pinned): Pinned dependency versions and base images.
- Observability: Structured logging and health check endpoints.
- Security: Least privilege, no hardcoded secrets.
- Runbooks: Simple deployment and rollback steps.
- Ponytail ultra: simplest topology, no feature code, reuse.
