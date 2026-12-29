# Day 3 Capstone – Evaluation Report

## 1. Project Overview

Day 3 implemented and evaluated:
- Retrieval-Augmented Generation (RAG)
- Guarded AI agent with tool execution
- Real Zendesk integration
- Evaluation and reporting

## 2. RAG Evaluation

**Test dataset:** 20 golden questions

| Metric | Result |
|---|---:|
| Total questions | 20 |
| Passed | 20 |
| Failed | 0 |
| Errors | 0 |
| Answer accuracy | 100% |
| Source accuracy | 100% |
| Average latency | 8,906.37 ms |

**Result file:** `rag_evaluation.csv`

Evaluation used custom keyword and source-matching checks. These results are not formal RAGAS metrics.

## 3. Agent Evaluation

**Test dataset:** 10 tool-behavior and safety tests

| Metric | Result |
|---|---:|
| Total tests | 10 |
| Passed | 10 |
| Failed | 0 |
| Errors | 0 |
| Success rate | 100% |
| Average latency | 2,554.75 ms |
| Audit entries added | 10 |
| Audit log verified | True |
| External inference API cost | $0 |

Tests covered:
- Knowledge retrieval
- Refund policy checks
- Local support ticket creation
- SEND action approval
- DELETE action approval
- Approved SEND and DELETE simulations
- Password input blocking
- Audit logging

**Result files:**
- `agent_evaluation.csv`
- `agent_evaluation.json`

The agent evaluation measures tool execution and safeguards, not autonomous tool-selection quality. SEND and DELETE tests used local simulations, not real external actions.

## 4. Real Zendesk Integration

Verified operations:
- OAuth authentication succeeded.
- Existing ticket retrieval succeeded.
- Ticket creation required explicit approval.
- One approved ticket was created successfully.
- Repeated creation with the same reference ID was detected by the local sync ledger.
- Created ticket retrieval was successful.

**Created ticket ID:** 4  
**Reference ID:** `DAY3-CAPSTONE-001`

## 5. Cost and Performance Notes

- External inference API cost: $0 for the tested local Ollama workflow.
- Local hardware, electricity, and maintenance costs are excluded.
- RAG average latency: approximately 8.91 seconds.
- Agent average latency: approximately 2.55 seconds.

## 6. Final Result

All recorded Day 3 evaluation tests passed:

- RAG: 20/20
- Agent: 10/10
- Zendesk integration: successful verification

The evaluation results demonstrate successful operation of the tested workflows. Scores reflect the implemented custom checks and should not be interpreted as formal RAGAS or production-scale performance benchmarks.

## 7. Evidence Files

All evaluation evidence is stored in:

`day3/Task4_Evaluation/results/`

- `rag_evaluation.csv`
- `agent_evaluation.csv`
- `agent_evaluation.json`
- `day3_evaluation_report.md`
