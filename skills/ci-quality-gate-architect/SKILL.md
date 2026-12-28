---
name: ci-quality-gate-architect
description: Architect shift-left GitHub Actions CI/CD quality and security gates with linting, static typing, unit/integration testing, dependency auditing, and SARIF reporting.
---

# CI/CD Quality Gate Architect

## When to Use
- Setting up or tightening GitHub Actions CI pipelines for Python, TypeScript, or AI microservices.
- Enforcing automated quality, test coverage, and security gates before pull request merges.
- Diagnosing slow, noisy, or non-deterministic CI pipelines.

## Workflow
1. **Fast-Fail Layered Pipeline**:
   - Stage 1 (< 60s): Formatting & linting (`ruff`, `eslint`), static type checking (`mypy`, `tsc --noEmit`), and secret scanning.
   - Stage 2 (< 3m): Unit tests with deterministic seeds and coverage thresholds.
   - Stage 3: Integration, API contract, and security/eval regression checks.
2. **Supply-Chain Hardening**:
   - Set minimal `permissions:` per workflow job (e.g., `contents: read`).
   - Use pinned lockfiles (`package-lock.json`, `uv.lock`, or pinned `requirements.txt`) and cache dependencies cleanly.
3. **Actionable Reporting**:
   - Emit machine-readable annotations (JUnit XML for tests, SARIF for security findings) so failures surface inline on PR diffs.
4. **Branch Protection Alignment**:
   - Require passing status checks and up-to-date branches before merge; avoid `continue-on-error: true` on critical quality gates.

## Verification
- Trigger the workflow on a real pull request and confirm all matrix jobs pass cleanly with zero hidden warnings.
- Verify a deliberate lint or test failure reliably blocks the merge check.
