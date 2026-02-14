# CLAUDE.md — DiscoBot (Procurement Copilot POC)

## Project Overview

DiscoBot is a **Procurement Copilot proof-of-concept** — a conversational AI agent that provides grounded, citation-backed guidance for e-procurement workflows. It acts as a modality concierge helping users navigate procurement integration paths (portal, punchout, hosted catalog, EDI, ServiceNow Service Bridge).

## Tech Stack

- **Language**: Python 3.12+ (stdlib only — no external dependencies for core logic)
- **Frontend**: Vanilla HTML/CSS/JavaScript (no frameworks)
- **Server**: stdlib `BaseHTTPRequestHandler` on port 8000
- **Data**: JSON schemas, YAML configs, plain-text corpus

## Project Structure

```
orchestrator/     # Core orchestration: intent classification, slot extraction, citation gate, tool routing
  router.py       # Main orchestration logic + consistency gate
  api_server.py   # HTTP server exposing /api/chat (singleton orchestrator)
  run.py          # CLI runner for testing
  logger.py       # Structured logging helper (stdlib logging)
retrieval/        # Retrieval engine: loads KB objects, matches by intent/keyword fallback
  engine.py       # Intent-mapped + keyword-based retrieval
  packer.py       # Citation packing utilities
tools/            # Read-only tool router (order status, invoice status, tracking)
  router.py       # Tool execution with audit logging
ui/               # Chat interface (vanilla JS)
  index.html      # Chat UI with citations panel
  app.js          # Frontend logic with scenario chips
  styles.css      # Warm color palette styling
kb_objects/       # 10 structured KB objects (workflow, feature, integration, policy)
schemas/          # JSON schemas for intents, KB objects, tools
corpus_raw/       # Source PDF (e-procurement-guide.pdf)
corpus_clean/     # Extracted/normalized text with section anchors
eval/             # Evaluation framework
  run_eval.py     # Eval harness: runs golden + adversarial tests
  golden/         # 10 hand-curated test cases
  adversarial/    # 10 boundary-enforcement test cases
  fixtures/       # Mock datasets for regression
docs/poc/         # POC playbook, personas, feature cards
conductor/        # Lightweight project tracking
```

## Running Locally

```bash
# Start API server
python -m orchestrator.api_server

# Open UI
# Navigate to ui/index.html in browser

# CLI testing
python -m orchestrator.run "Where is PO 12345?"

# Run eval harness (20 tests: 10 golden + 10 adversarial)
python -m eval.run_eval
```

## Hard Safety Gates (Must Never Be Violated)

1. **Citation Gate**: Every factual answer MUST include at least 1 citation. If retrieval returns nothing, respond "I don't have grounding" and ask for the missing identifier.
2. **Tool Gate**: No tool call unless required slots exist. No state-changing tools (read-only only in POC).
3. **Consistency Gate**: Same inputs must produce same modality recommendations (deterministic).

## Code Conventions

- No external dependencies — stdlib only for core logic
- JSON for all data interchange
- Path handling uses `os.path.join` with base_path anchor
- Intent classification is keyword-based (simple, deterministic)
- Slot extraction uses regex patterns for order_id, invoice_id, tracking_number, carrier
- All tool calls audited to `tools/audit.log` (timestamp, intent_id, tool, args, confirmation)
- Citations are first-class outputs with unique IDs and source_ref
- Tool responses are mocked for POC scope

## Key Design Principles

- **Fail-closed**: Refuse to answer without grounding rather than hallucinate
- **Citation-first**: Citations are mandatory, not optional
- **Read-only tools**: No state-changing operations in POC
- **Simple stack**: No frameworks, databases, or ML models — pure logic + retrieval
- **Audit everything**: All tool calls logged for safety/compliance

## Not Yet Set Up

- No CI/CD, Docker, or linting config
- No pytest (eval harness exists but not pytest-based)
- Retrieval is keyword-based; no embeddings or semantic search yet
