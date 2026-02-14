# Feature Card: Modality Concierge

User intent
- Determine the right procurement modality for a customer scenario.
- Provide a clear recommendation with the next steps.

Allowed actions
- Ask a short intake (2-5 questions) about system, approvals, catalog size, and automation needs.
- Provide a recommended modality with citations.
- Generate an integration checklist artifact and timeline band.

Disallowed actions
- No state-changing actions (no order placement, no approvals).
- No claims of real-time catalog API search unless a sanctioned endpoint exists.

Required citations
- Support for portal approval routing.
- Punchout round-trip flow and EDI 850/810.
- Hosted catalog limit and pricing staleness.
- EDI/B2B formats and transports.
- ServiceNow Service Bridge and API surface.

Success metric
- At least 80% correct modality selection on the eval set.
- Deterministic output for identical inputs.
- Checklist output contains a timeline band and testing steps.

Primary objects
- integration, requisition, approval, po, invoice.

Inputs/slots
- client_system (Coupa/Ariba/ServiceNow/etc.)
- approvals_required (yes/no)
- catalog_mode (dynamic/hosted)
- automation_scope (po_only, po+invoice, full_edi)
- pricing_freshness (real_time_ok, weekly_ok)

Fail-closed behavior
- If key intake slots are missing: respond with a clarification question and no modality recommendation.

Demo snippet
- “We need procurement approvals and automatic order status updates.”

Expected output
- Recommendation: punchout or ServiceNow Service Bridge.
- Checklist artifact with timeline band and test steps.
