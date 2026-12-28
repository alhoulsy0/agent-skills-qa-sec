---
name: playwright-api-qa
description: Design and implement deterministic Playwright E2E and Pytest REST API contract tests with zero-flake selectors, schema validation, and CI quality gates.
---

# Playwright & API QA Architect

## When to Use
- Authoring new Playwright end-to-end tests or repairing flaky browser specs.
- Adding REST API contract, schema, and negative-path validation suites with Pytest.
- Establishing deterministic pre-merge CI quality gates for web and microservice apps.

## Workflow
1. **Risk-Based Scope**: Map critical user journeys (auth, checkout/core writes, RBAC boundaries) before writing low-value UI tests.
2. **Locator Discipline**:
   - Prefer role-based (`getByRole`), label (`getByLabel`), and explicit `data-testid` locators.
   - Ban brittle CSS nth-child chains and arbitrary `sleep()` / `waitForTimeout()` calls.
3. **API Contract Layer**:
   - Validate HTTP status codes, JSON response schemas, error payloads, and idempotency keys via API-level tests before testing through the browser.
   - Include negative cases: malformed inputs, expired tokens (`401`), unauthorized roles (`403`), and rate limits (`429`).
4. **Isolation & Determinism**:
   - Seed independent test data per worker/test; never depend on execution order.
   - Capture trace/video/screenshot strictly on failure (`retain-on-failure`) for fast CI triage.

## Verification
- Run the full suite 3 consecutive times (`--repeat-each=3` or parallel workers) to confirm zero flakiness.
- Verify CI workflow archives Playwright traces and JUnit XML reports on failure.
- Confirm runtime stays within the target PR feedback budget (< 5 minutes for smoke suite).
