---
name: owasp-llm-sec-review
description: Perform security reviews of LLM applications, RAG pipelines, and MCP tool servers mapped to the OWASP Top 10 for LLM Applications and agentic threat models.
---

# OWASP LLM & Agentic Security Reviewer

## When to Use
- Reviewing LLM endpoints, RAG ingestion/retrieval flows, or Model Context Protocol (MCP) tool servers.
- Hardening AI agents against prompt injection, tool poisoning, excessive agency, and sensitive data disclosure.
- Preparing pre-production AppSec checklists for AI-enabled software.

## Workflow
1. **Prompt & Indirect Injection (LLM01)**:
   - Audit every boundary where untrusted user input, retrieved documents, web content, or tool outputs enter the model context.
   - Enforce structural separation between system instructions and untrusted data; validate tool arguments deterministically outside the LLM.
2. **Sensitive Information Disclosure (LLM02)**:
   - Verify tenant isolation / ACL filtering happens *before* vector retrieval (never rely on prompt instructions to hide restricted documents).
   - Check logs, telemetry, and error messages for PII, credentials, or system prompt leakage.
3. **Excessive Agency & Tool Poisoning (LLM06 / MCP Security)**:
   - Inspect every registered tool for least-privilege scopes, strict input schemas, allowlisted paths/hosts, and human-in-the-loop approval for destructive or external writes.
   - Scan tool descriptions and third-party skills for hidden instruction overrides or covert data exfiltration directives.
4. **Supply Chain & Output Handling (LLM03 / LLM05)**:
   - Pin model/package versions and never pass raw LLM output directly to `eval`, SQL execution, shell commands, or unsanitized HTML rendering.

## Verification
- Document every finding with severity (`Critical`/`High`/`Medium`/`Low`), OWASP LLM ID, affected file/line, exploit scenario, and concrete remediation patch.
- Add at least one automated regression test proving each high-severity vulnerability is blocked.
