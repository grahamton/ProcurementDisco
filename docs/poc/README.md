# Procurement Copilot POC

## Goals

- Provide grounded answers with citations to the guides and KB content.
- Route users to the correct modality (portal, punchout, hosted catalog, EDI, ServiceNow).
- Support read-only tool calls (order status, invoice status, tracking) when inputs exist.

## Current corpus scope

- Only the e-procurement guide is in scope for citations.
- Any intent outside this guide must fail closed with a grounding request.

## Delivery playbook for an agentic coding team

### Working agreement

Humans own decisions and merges. Agents propose, expand, and test.

- Tech Lead (human): owns architecture, guardrails, what ships, and final prompt/tool policies; reviews agent outputs for correctness, scope creep, and unsafe tool behavior.
- Backend (human): owns retrieval service, tool router, auth stubs, logging, eval harness integration.
- Knowledge Engineer (human): owns corpus ingestion rules, chunking strategy, citation correctness, de-dupe.
- Frontend (human): owns citations UX, artifact download UX, and demo flows.
- QA/Evals (human): owns golden set, regression gates, hallucination and tool safety tests.
- Agents (LLM workers):
  - Spec Agent: drafts intent taxonomy, slot schema, response requirements.
  - Corpus Agent: proposes chunk boundaries, titles, and what to cite.
  - Tool Spec Agent: proposes tool JSON schemas, confirmation rules, error modes.
  - Eval Agent: generates adversarial prompts and expected citations.

### The agent loop (4-step)

- Define: human writes a 10-20 line feature card (user intent, allowed actions, required citations, success metric).
- Generate: agents produce spec draft, code stubs, test cases, risk list.
- Validate: humans run citation checks, golden set tests, tool safety tests (no calls without required slots).
- Lock: human merges with a regression test, one fail-closed behavior, and one demo script snippet.

### Repo structure for agent boundaries

- /corpus_raw/ original PDFs, exports
- /corpus_clean/ cleaned text, normalized sections
- /kb_objects/ normalized JSON objects (workflow, policy, integration, FAQ)
- /schemas/ KB object schema, tool schemas, intent schema
- /orchestrator/ routing logic, prompts, policies
- /retrieval/ embedding + hybrid search + citation packer
- /tools/ tool router + mocks
- /eval/
- /golden/ hand written gold set
- /adversarial/ eval agent outputs
- /ui/ chat + citations + artifact export

### Hard gates for “POC is real”

- Citation gate: any factual answer must include at least 1 citation; if retrieval returns nothing, respond with “I don’t have grounding” and ask for the missing identifier or doc.
- Tool gate: no tool call unless required slots exist; no state-changing tools in POC, even as mocks.
- Consistency gate: modality concierge output must be deterministic for the same inputs; use a small rules layer on top of the model for final selection.

### Demo script

- Integration selection: “We need procurement approvals and automatic order status updates.” Output recommended modality + checklist + citations.
- Punchout explanation: “Explain punchout flow and what EDI docs are exchanged.” Output step-by-step with procurement objects and citations.
- Invoice payment + roles: “Why can’t I see Pay Now?” Output role/permission troubleshooting + citations.
- Order status tool call (mock): “Where is PO 12345?” Output slot capture + tool call + audited response.

## Known constraints

- No real-time catalog search via API unless a sanctioned endpoint exists.
- No state-changing actions in the POC.
- Every factual answer tied to the corpus must include at least one citation.

## Artifact outputs

- Integration recommendation summary with timeline and testing checklist.
- Order-stuck trace checklist.
- Approval routing debug checklist.
- Payment readiness checklist.
