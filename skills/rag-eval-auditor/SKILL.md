---
name: rag-eval-auditor
description: Audit Retrieval-Augmented Generation (RAG) and LLM pipelines for retrieval precision, faithfulness, hallucination rates, latency budgets, and NIST AI RMF compliance.
---

# RAG & LLM Evaluation Auditor

## When to Use
- Evaluating or benchmarking a RAG pipeline (vector, BM25, or hybrid search with RRF/re-ranking).
- Setting up automated regression checks with Ragas, DeepEval, or custom golden datasets.
- Auditing an AI feature for hallucinations, context leakage, or latency regressions prior to release.

## Workflow
1. **Golden Dataset Hygiene**:
   - Maintain version-controlled evaluation sets covering: in-domain factual queries, multi-hop questions, unanswerable/out-of-scope queries (abstention tests), and adversarial prompts.
   - Separate retrieval ground truth (`expected_doc_ids`) from generation ground truth (`expected_claims`).
2. **Retrieval Metrics**:
   - Measure **MRR@5**, **Recall@K**, and **NDCG@K** independently from the LLM generator.
   - Compare dense-only vs. hybrid (Dense + BM25 + Reciprocal Rank Fusion + Cross-Encoder re-ranking).
3. **Generation & Groundedness Metrics**:
   - Score **Faithfulness** (claims supported strictly by retrieved context), **Answer Relevancy**, and **Abstention Accuracy** on unanswerable inputs.
   - Track **P50 / P95 end-to-end latency** and token cost per query.
4. **Governance & Release Gate**:
   - Map test artifacts to **NIST AI RMF** (`Measure` & `Manage`) and **ISO/IEC 42001** audit trails.
   - Fail CI if Faithfulness drops below threshold or P95 latency exceeds SLA.

## Verification
- Produce a machine-readable JSON/Markdown evaluation report comparing current branch vs. baseline.
- Confirm zero regressions on abstention (unanswerable) and citation-grounding test cases.
