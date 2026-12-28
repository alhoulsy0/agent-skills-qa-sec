# Agent Skills Pack — QA Automation, AI Evals & OWASP Security

[![CI](https://github.com/alhoulsy0/agent-skills-qa-sec/actions/workflows/ci.yml/badge.svg)](https://github.com/alhoulsy0/agent-skills-qa-sec/actions/workflows/ci.yml)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

An open-source, cross-agent **`SKILL.md`** library tailored for **QA Automation**, **RAG/LLM Evaluation**, **OWASP LLM Security**, and **CI/CD Quality Gates** — bundled with a zero-dependency Python **Skill Schema & Security Validator CLI** that blocks malformed or poisoned skill instructions in CI.

Compatible with **Antigravity**, **Claude Code**, **Cursor**, **Codex**, and **Gemini CLI**.

---

## Architecture

```mermaid
flowchart LR
    A[skills/*/SKILL.md] --> B[validator.validate_skills CLI]
    B --> C{Spec & Security Checks}
    C -->|YAML Frontmatter & Naming| D[Pass / JSON Report]
    C -->|Prompt Injection & Exfiltration Scan| E[Fail CI Quality Gate]
```

---

## Included Skills

| Skill | Pillar | Purpose |
| :--- | :---: | :--- |
| **[playwright-api-qa](skills/playwright-api-qa/SKILL.md)** | Quality | Deterministic Playwright E2E + Pytest API contract testing with zero-flake discipline |
| **[rag-eval-auditor](skills/rag-eval-auditor/SKILL.md)** | AI Evals | Hybrid RAG retrieval (MRR@5, Recall@K), Faithfulness, latency SLAs & NIST AI RMF governance |
| **[owasp-llm-sec-review](skills/owasp-llm-sec-review/SKILL.md)** | Security | OWASP LLM Top 10 & MCP tool-poisoning / prompt-injection security review workflow |
| **[ci-quality-gate-architect](skills/ci-quality-gate-architect/SKILL.md)** | DevSecOps | Fast-fail layered GitHub Actions CI/CD quality and SARIF security gates |

---

## Quick Start

### 1. Use a Skill in Your Coding Agent
Copy any folder from `skills/` into your agent's skills directory (for example `~/.gemini/config/skills/` or `.claude/skills/`).

### 2. Validate Skills Locally or in CI
```bash
git clone https://github.com/alhoulsy0/agent-skills-qa-sec.git
cd agent-skills-qa-sec
pip install -r requirements.txt

# Validate all skills in strict mode (schema + security anti-pattern scan)
python -m validator.validate_skills --skills-dir skills --strict

# Emit machine-readable JSON for CI dashboards
python -m validator.validate_skills --skills-dir skills --strict --json

# Run unit & security test suite
python -m pytest -v
```

---

## Security Checks Built into the Validator
- **Frontmatter & Directory Integrity**: Ensures valid YAML frontmatter, kebab-case naming, and exact directory-to-name matching.
- **Prompt Override Detection**: Flags hidden instruction-override patterns (`ignore previous instructions`).
- **Remote Execution / Exfiltration Guard**: Flags piped remote shell execution (`curl ... | bash`) and accidental hardcoded GitHub tokens (`ghp_`, `gho_`, `github_pat_`).

---

## License

Licensed under the [MIT License](LICENSE).
