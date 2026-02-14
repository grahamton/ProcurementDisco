# Insight.com Procurement and eProcurement Services: PDF Extraction, Workflow Map, and Agentic AI Knowledge Base Design

## Source corpus and method

This research is anchored in two official Insight PDF guides (both labeled “Insight Proprietary & Confidential”) and Insight’s online knowledge base and procurement service pages. citeturn14view0turn14view3turn3view0

Primary documents analyzed:

- **Procurement Guide (20 pages)** — “INSIGHT Procurement” (© 2025). citeturn0view0turn14view0turn14view1  
- **E‑Procurement Guide (52 pages)** — “E‑Procurement” (© 2025). citeturn0view1turn14view3turn14view4  
- **Insight Knowledge Base landing page** (shows “Procurement Guide” and “E‑procurement Guide” entries among procurement-related resources). citeturn25view8  

Per PDF-handling requirements, key PDF pages were rendered as screenshots to validate diagrams and formatted “tables” (approval routing flow, Service Bridge diagram, Coupa Q&A blocks). citeturn14view5turn14view6turn14view7  

Throughout, the report distinguishes:
- **Extracted facts** (cited) from Insight sources and Microsoft documentation.
- **Design analysis & recommendations** (explicitly framed as proposals).

---

## Extraction from the Insight Procurement Guide

The Procurement Guide presents Insight’s operational procurement and fulfillment model for technology rollouts and ongoing purchasing, spanning evaluation/forecasting through shipping, invoicing, returns, and logistics. citeturn14view1turn1view0  

### Procurement lifecycle coverage and “what Insight does”

The guide’s table of contents indicates a full lifecycle scope: product evaluations, roadmaps, forecasting; rollout management; inventory programs; quoting; order tracking and change management; shipping policies; returns; and lab processing. citeturn14view1turn1view0  

**Product evaluations** are described as a formal process where Insight secures evaluation products (including negotiation with manufacturers/publishers), targets delivery “within five business days,” and typically uses a “30 days” evaluation period (with the ability to extend based on partnerships). citeturn1view0  

**Forecasting and rollouts** are framed as requiring cross-functional coordination and proactive issue resolution (run rate history + project forecasting + market trend review), and they emphasize “proven processes,” “user-friendly tools,” and strong coordination of procurement/configuration/logistics. citeturn1view0turn14view2  

### Inventory and availability strategy

The guide describes a multi-channel strategy for mitigating shortages. In its “Product Delivery and Availability” section, Insight states it uses a “five-step procurement strategy” to combat constraints. citeturn22view1turn22view2  

Concrete mechanisms described include:

- Maintaining primary inventory in distribution centers and “privatizing” inventory with major partners to support rollouts. citeturn22view2  
- Using nationwide distributors as “second sourcing.” citeturn22view2  
- “Trade or borrow” from other Insight clients’ privatized inventory. citeturn22view3  
- Calling from manufacturers’ distribution spreadsheets when a product is hard to procure. citeturn17view5turn22view3  
- Using distribution contacts/partners to procure product as needed. citeturn22view3  

The guide also provides scale/throughput claims: distribution centers totaling “over 700,000 square feet” and “$100 million in on-hand inventory,” shipping an average of “143,000 orders monthly,” with order accuracy “over 99%.” citeturn22view2  

### Invoicing, EDI, and consolidation

“Purchase Order Invoice Consolidation” describes Insight’s standard billing flow (invoice generated upon shipment via overnight batch process) and states it can accommodate client invoicing requirements by region/cost center and can transmit invoices via **EDI transactions** and/or summary billing methodology. citeturn22view0turn21view0  

### Quotes as a workflow object

The guide makes quotes first-class: it commits to responding “immediately or within four hours depending on complexity,” says quotes are valid for “30 days,” and allows quotes via the e‑procurement portal or account team (email/phone/fax). It also states users can save cart items as a quote and later convert the quote into an online order (if authorized). citeturn22view1turn22view2  

### ASNs, order tracking, carrier integration, and order changes

The guide describes **Advanced Shipment Notifications (ASNs)** as both an online portal behavior and an email notification; it details that ASNs can be turned off, an additional email recipient can be added, and ASNs are available for web orders and for non-web orders placed through Insight ordering systems by the account team. citeturn15view1turn15view2  

It enumerates ASN contents: product, quantity, bill-to/ship-to, serial number (if applicable), tracking number for proof of delivery, and other PO details captured at order entry. It also states users with permissions can add an ASN for future shipments from an order. citeturn15view1turn17view6  

For order tracking, the guide says end users can review purchase orders and track shipped orders; visible fields include invoice number, order date, PO number, ship date, and carrier tracking links (explicitly referencing major carriers like **entity["company","FedEx","logistics company"]** and **entity["company","UPS","logistics company"]**). It states Insight integrates order processing/labeling/tracking systems with major freight carriers and hyperlinks tracking numbers to carrier tracking systems. citeturn15view2turn22view4  

For order changes, the guide states orders can be changed if they have not shipped; if they have shipped, the account team helps obtain a return authorization and place/expedite the changed item as needed. citeturn22view4turn22view5  

### Shipping policy primitives

Shipping content includes:

- Freight cost treatment: shipping/freight costs determined at order time based on order weight, ship-to, and delivery method; Insight’s policy is “prepay and add” to invoice. citeturn15view5turn17view8  
- Cutoffs and same-day shipping: orders with in-inventory items can ship same day if received by a cutoff time (3:00 p.m. Central Time) and no configuration services are needed. citeturn17view7turn21view5  
- FOB and risk/title terms (F.O.B. origin, risk transfer at dock, software title remaining with licensor). citeturn15view5turn17view8  
- Backorders/partial shipment rules and proof-of-delivery access (including proof-of-delivery visibility on insight.com). citeturn15view3  

---

## Extraction from the Insight E‑Procurement Guide

The E‑Procurement Guide describes Insight’s “complimentary, fully customizable” e‑procurement platform on insight.com, its core platform features, integration formats, and several specialized procurement modules (Service Bridge, renewals, online payments, Microsoft CSP, etc.). citeturn13view0turn14view4  

### Core platform positioning and key value claims

The guide recommends Insight’s platform as making the buying process “easier, more efficient, and data-driven,” providing “near real-time access” to product information, availability, and custom pricing; and it ties reduced complexity to reduced purchasing time and increased order accuracy through system integrations. citeturn13view0  

It lists major platform benefit pillars:

- Procurement integration (third-party system integration if the customer supports standards such as cXML, API, EDI, etc., and references experience with providers including ServiceNow, Ariba, Coupa, Oracle, PeopleSoft, and SAP via EDI/OCI/xCBL/cXML). citeturn13view0  
- Reporting and asset lifecycle visibility (including Enterprise License Dashboard and Renewals/Warranty visibility). citeturn13view0  
- Custom pricing validation by an e‑procurement specialist. citeturn13view0  
- Company standards (pre-approved products and frequently purchased items, including compatible accessories on a single page). citeturn13view0  
- Automated approval routing (configurable rules; approver + requester dashboards; email notifications; real-time status). citeturn13view0turn16view0  
- Data security delivered through an iPaaS cloud integration platform. citeturn13view0turn19view5  

### Client Management System and internal stack signals

The guide explicitly states that Insight utilizes **entity["company","SAP","erp software vendor"]** as its internal ERP system for managing client account information and supports order entry and inventory control functions. citeturn14view5turn13view0  

This is one of the strongest direct “stack signals” for integration planning because it implies:
- catalog/pricing/account data sources often originate in SAP-backed systems, and
- procurement integrations likely terminate (directly or indirectly) into SAP-driven order and invoice workflows. citeturn14view5turn25view3  

### Guided purchasing, standards lists, and approval routing workflow

Guided purchasing is described as creating a “pool of options” and walking employees through complementary products/services while maintaining standards; it lists features like custom bundles and customizable descriptions. citeturn14view5turn13view0  

A visual workflow shows: log in → locate products (search/company standards list/quote history) → checkout → approval decision → if approval required, route to approvers before order placement. citeturn14view5  

Approval routing is described as replacing manual requisition processes with flexible, automated approval workflows with configurable rules (chain of command, currency tiers, wildcard rules), real-time requisition history visibility, and configurable reminder notifications. citeturn16view0  

### Software license agreements and contract-aware buying

The platform claims to integrate software license agreements into the catalog to identify/track contractual license agreements, show expiration/product levels, and default to the best price (plus guardrails to avoid off-contract purchasing). citeturn14view5turn13view0  

### Custom data capture at checkout

The guide describes capturing custom order-level data to facilitate order tracking and reconciliation (e.g., cost center/department/GL codes), validating data formats, and using those fields to establish approval paths. citeturn13view0  

### Integration formats, punchout flow, and EDI specifics

The guide lists integration formats/methods including cXML, XML, OCI, EDI, and xCBL, and notes EDI standards compliance with ASC X12 and support for transmitting EDI ANSI X12 versions (3020 through 4010, and elsewhere through 5010) via channels including OpenText, AS2, HTTP/S, FTP, cXML, or xCBL. citeturn18view0turn18view1turn18view5  

It also includes a concrete “B2B punchout procurement order process” sequence:

1) log into procurement platform  
2) punchout to customized catalog  
3) add items to shopping cart  
4) obtain approval  
5) **EDI 850** PO sent to Insight  
6) order fulfilled  
7) product received and **EDI 810** invoice received citeturn18view1  

This flow is critical for agent design because it defines the canonical object transitions (cart → approval → EDI 850 → fulfillment → EDI 810). citeturn18view1  

### Client-specific bundling and product conditioning

Insight describes bundling/product conditioning such as pre-loading software, mirroring client bundles/standards, configuring portals to display pre-agreed items and bundles, and marking approved SKUs; it emphasizes using “Company Standards” to guide decision-making and to bundle hardware/software/services. citeturn19view9turn20view0  

### Reporting and inventory reporting

The guide claims “best-in-class reporting” and provides a structured table of example standard reports (Ad-hoc, invoiced orders, open orders, sales history, shipping report, software license contract summary, etc.), with formats including CSV/XLS/HTML/PDF and global applicability flags. citeturn20view1turn20view2  

Inventory reports are described as available for clients with stock in Insight warehouses (e.g., Client Owned Inventory/COI) and are delivered as CSV/Excel reports. citeturn19view4  

### iPaaS definition and the platform’s security posture

The guide defines iPaaS as a cloud integration platform connecting data, applications, processes, and systems, with a goal of simplifying integration and requiring “little programming knowledge” for some integration tasks. citeturn19view5  

In a later security Q&A, the guide states Insight’s internet-connected ordering systems use **TLS 1.2** by default with an **RSA 2048-bit** key and advises consulting an account manager for additional B2B security requirements. citeturn20view5  

### B2B implementation timeline

The guide provides implementation durations and tasks:

- “Automation” — two weeks (credentials, connectivity testing, PO/invoice testing)  
- “New client implementation” — six weeks (credentials, connectivity testing, site development including custom catalog and company standards, PO/invoice testing)  
- “New vendor” — eight weeks (gather vendor requirements, credentials/connectivity testing, site development, PO/invoice testing) citeturn20view4turn19view9  

### Service Bridge and ServiceNow integration

The guide describes Service Bridge as a **entity["company","ServiceNow","workflow platform vendor"]** capability enabling Insight to deliver an integrated ordering experience and support sustainability requests, offering a customized catalog and end-to-end service delivery medium (including device lifecycle offerings). citeturn14view6turn16view8  

It further states that the Service Bridge-powered product ordering capability extends procurement catalog items directly into a client’s ServiceNow platform, automates procurement, reduces the need to switch platforms, requires “minimal coding,” and provides order visibility “from within your ServiceNow instance.” citeturn16view8turn17view1  

A later integration Q&A states Insight supports ServiceNow integration via four APIs: **Order Placement, Order Status, Invoice, and Track**, and provides catalog content via flat file for client loading into ServiceNow. citeturn18view5  

### Renewals Hub

The Renewals Hub is described as integrated into the web user journey, supporting self-service to request/view/convert renewal quotes, with advance notifications of upcoming renewals and a “single pane of glass” overview of subscriptions and warranties nearing renewal. citeturn17view2turn16view5  

### Online payments and invoice payment flow

The guide describes a redesigned invoice-payment process where users click a link on an invoice to a landing page, then either log into an Insight account or pay as guest; it supports ACH/debit and paying multiple invoices at once, and it allows saving payment methods for logged-in users. citeturn16view6turn18view2  

For logged-in payments, it states the “Pay Now” action redirects users to **entity["company","PNC","us bank"]** Payer Express in a pop-up window. citeturn18view2  

### Microsoft CSP and CCX

The guide includes “Microsoft CSP Product Features on CCX,” describing:

- CSP product & pricing catalog across Microsoft program products (including NCE, Azure Plan, etc.) citeturn16view7  
- customer sync into CCX, including upload of CSP customers from SAP ERP and synchronization of CSP customers from Microsoft Partner Center with subscriptions (batch mode) citeturn16view7  
- invoice and reporting features (invoice PDFs, payment status, credit card management, billable item reports, Azure consumption reports). citeturn17view4  

This adds a second strong “stack signal”: CCX + SAP + Partner Center synchronization implies multi-system identity/customer mapping and batch sync constraints that an AI agent must respect. citeturn16view7turn17view4  

---

## Insight procurement ecosystem on Insight.com: services, integrations, knowledge base, and Nia

### Procurement services and procurement integration as “front door” offerings

Insight’s procurement services page positions Insight as an end-to-end IT procurement partner and explicitly points to “procurement integration” via myInsight and system integrations as a named offering. citeturn2view4  

The procurement integration service page states the objective is to unify existing tools and processes with a myInsight account and emphasizes that integration should support data exchange without manual intervention. citeturn25view0turn25view1  

It enumerates what’s included:

- Punch-out/round trip access from the customer’s preferred e‑procurement system citeturn26view0  
- integration methods including EDI, XML, cXML, and API technology citeturn26view0  
- invoice transmission via EDI to eliminate typing/faxing documents citeturn26view0  

It also claims support for “500+ supplier systems” and lists supported solution providers and integration formats/documents, including a list of supported EDI transaction types (850/810/855/820/856/etc.) and transport options (AS2/FTP/VAN). citeturn26view1turn26view3  

### EDI/B2B knowledge base article: connection model, hosted catalog workflow, and constraints

The “Insight Electronic Data Interchange (EDI)/Business-to-Business (B2B)” knowledge base article adds operational details:

- Clients often use third-party providers (examples include Ariba, Coupa, OSN, GHX, JAGGAER), and fees may apply; Insight also pays a fee to transact through third-party platforms. citeturn26view4  
- Orders typically transmit via HTTPS URL, but some clients submit EDI via **entity["company","OpenText","edi integration vendor"]**, AS2, SFTP, or email. citeturn26view4  
- Insight supports ServiceNow integration with four APIs (Order Placement, Status Update, Tracking, Invoice Status) and supplies catalog content as flat files for ServiceNow ingestion. citeturn26view4  
- Supported integration formats include cXML, XML, OCI, EDI, xCBL; EDI aligns to ASC X12. citeturn26view4turn26view5  

It also provides a “Hosted Catalog” workflow and limitation:

- Hosted catalog is limited to ~30K parts or fewer; Insight cannot provide the entire product list. citeturn25view3  
- Insight requires the client’s part list; then creates a report pulling product information and current pricing from SAP on a schedule (weekly/bi-monthly/monthly); sales team maps to client template and emails it or loads it into a platform; then customer searches and orders in their system; the order goes through a “translator” and is sent to SAP. citeturn25view3  
- Hosted catalog drawback: pricing might not be up to date because Insight can only update once per week. citeturn26view5turn26view6  

### myInsight procurement platform: role-based dashboards, reporting, and supplier-system reach

The myInsight procurement platform article frames myInsight as removing barriers between vendors and lines of business and positions it as a “single source” for purchasing and reporting. citeturn25view4turn25view5  

It states myInsight can integrate with “more than 500 supplier systems” and highlights dashboards with recent workflows/orders/invoices/spend data and customizable panes aligned to user roles. citeturn25view5  

### Knowledge base structure and discoverability

The knowledge base page presents a search-oriented support model with filters/categories such as “E-commerce guides,” “Electronic Invoicing,” “Managing orders,” and more. It explicitly lists the Procurement Guide and E‑procurement Guide entries (dated in the listing). citeturn25view8turn3view0  

### Nia chatbot presence: what is observable and what cannot be confirmed from public text extraction

The site UI includes a prominent navigation element labeled “Nia,” and procurement-related pages include “Chat now” / “Chat with us” calls-to-action. citeturn25view7turn25view6turn3view0  

However, the accessible HTML text extraction for the knowledge base page does not provide a public description of Nia’s capabilities or a transcript of its behavior. The most defensible conclusion from the extracted artifacts is that **Insight offers a named chat entry point (“Nia”) and promotes chat-based support**, but **its exact current functionality cannot be verified from the provided content alone**. citeturn25view7turn3view0  

This gap is itself a strong target for agentic AI improvement: procurement users need deterministic, citation-backed answers and action routing; a bot without strong grounding and tool integration will underperform in this domain.

---

## Comparative tables: guides, service modalities, workflows, and AI opportunities

### Procurement Guide vs E‑Procurement Guide: scope and AI leverage

| Dimension | Procurement Guide | E‑Procurement Guide | AI/agentic leverage points |
|---|---|---|---|
| Primary scope | Operational procurement lifecycle and fulfillment (rollouts, inventory, shipping, returns). citeturn14view1turn22view5 | Digital procurement platform features + integrations (approval routing, standards catalogs, EDI/cXML/OCI, ServiceNow, CSP, payments). citeturn14view4turn18view1turn16view8turn18view2 | Agent should unify “policy + process” answers (from Procurement Guide) with “digital steps + integrations” answers (from E‑Procurement Guide) into one intent model. citeturn20view1turn22view4 |
| Key workflow objects | Quote → order; ASN → track → delivery; order change → return authorization; shipping rules and cutoffs. citeturn22view1turn15view1turn22view4turn21view5 | Catalog standards → guided purchasing → approval routing; punchout/round trip; EDI 850/810; Service Bridge ordering in ServiceNow; Renewals Hub; invoice pay via landing page. citeturn14view5turn18view1turn16view8turn17view2turn18view2 | Agentic workflows can validate prerequisites and guide end-users through the correct object transition (“cart vs requisition vs PO vs invoice”) and then call tools/APIs where available. citeturn18view1turn18view5turn23search0 |
| Integration touchpoints | EDI invoicing possible; carrier tracking links; portal shows details and status. citeturn22view0turn22view4 | iPaaS integration platform; formats/methods (EDI/XML/cXML/OCI/xCBL/API); ServiceNow APIs & flat-file catalog ingest; CCX sync from SAP ERP and Partner Center; payment provider redirect. citeturn19view5turn18view1turn18view5turn16view7turn18view2 | Natural “tool layer” candidates: Order Status, Track, Invoice Status, Order Placement (explicitly stated ServiceNow APIs); invoice-payment deep links; renewal quote retrieval; reporting queries. citeturn18view5turn18view2turn17view2turn23search0 |

### Insight procurement modalities: user workflow and integration architecture

| Modality | Where user works | Canonical workflow | Integration primitives | Notable constraints | Agentic AI enhancements |
|---|---|---|---|---|---|
| insight.com / myInsight portal | Insight web platform | search/standards list → cart → checkout → approval (if required) → order; dashboards + reports. citeturn14view5turn25view5 | Approval routing rules + dashboards; custom order fields to drive approvals; reporting exports. citeturn16view0turn13view0turn20view2 | Requires correct role/permission model and data quality in custom fields. citeturn13view0turn25view5 | “Conversational command line” for procurement: create requisition, explain approval status, generate compliant bundle from standards list, summarize spend from reports. citeturn16view0turn23search9turn23search0 |
| Punch-out / round trip from customer e-proc system | Customer ERP/e-proc platform | launch punchout → shop in customized catalog → cart → approval → PO → fulfillment. citeturn26view0turn18view1 | cXML/OCI/EDI/XML + PO and invoice documents; EDI 850/810 mentioned in punchout sequence. citeturn18view1turn26view3 | Multi-party coordination (third-party provider may own support); integration must avoid manual intervention. citeturn26view4turn25view1 | Agent can diagnose “where the order stalled” (cart return vs approval vs PO transmit) and package an escalation bundle for the right party (client IT vs third-party vs Insight). citeturn18view1turn26view4turn23search9 |
| Hosted catalog | Customer system consumes periodic catalog file | define part list → Insight pulls pricing from SAP on schedule → client loads → users order → translator → SAP. citeturn25view3 | Flat files + scheduled updates; translator ingestion into SAP. citeturn25view3 | Catalog limited (~30K parts); pricing may lag up to a week. citeturn25view3turn26view6 | Agent can warn users about “price freshness,” suggest alternative (punchout) when real-time pricing is required, and validate part-list governance. citeturn25view3turn18view0 |
| B2B/EDI exchange | Customer + third-party network | electronic PO/invoice and related documents | EDI X12 docs (850, 810, 856, etc.) via AS2/FTP/VAN; OpenText option; HTTPS/SFTP/email options. citeturn26view3turn26view4turn18view5 | Third-party fees and shared accountability; document-level failures can be opaque without tracing. citeturn26view4 | Agent can become a “document trace assistant,” correlating PO/invoice/tracking status across systems and explaining next action by failure mode (missing 997 ack, etc.). citeturn26view3turn23search0 |
| ServiceNow Service Bridge | Customer ServiceNow instance | view remote catalog → request/order (in SN) → Insight fulfillment → status visibility in SN. citeturn16view8turn17view1turn17view1 | ServiceNow-to-ServiceNow “plugins”; four APIs (Order Placement/Status/Invoice/Track); catalog via flat file. citeturn18view5turn16view8 | Requires alignment to ServiceNow configuration and content loading patterns; minimal coding claim suggests configuration-heavy. citeturn16view8turn17view1 | Agent can embed in ServiceNow: guided request creation, policy checks, status summarization, proactive alerts, and seamless handoff to human support with context. citeturn18view5turn23search3turn23search0 |

---

## Agentic AI opportunity analysis for Insight procurement

This section identifies agentic opportunities by aligning to the *explicit workflows and integration points* in Insight content (approval routing, punchout, EDI documents, ServiceNow APIs, renewals, payments, shipping/ASNs). citeturn16view0turn18view1turn18view5turn17view2turn15view1  

### Highest-leverage “agent moments” grounded in Insight’s documented processes

**Procurement onboarding and modality selection**  
Insight supports multiple procurement modalities (portal, punchout/round trip, hosted catalog, EDI/B2B, ServiceNow Service Bridge). Users often struggle to determine which is appropriate. An AI agent can run a structured intake (systems in use, need for real-time pricing, approval needs, required docs, ServiceNow footprint, global currency needs) and recommend the correct path, grounded in Insight’s own list of supported integration methods and systems. citeturn26view0turn26view1turn18view0turn18view4  

**Approval routing and guided purchasing co-pilot**  
The approval workflow is explicit and configurable, with dashboards and notification behaviors. An agent can:  
- explain “why this requisition routed to X approver,”  
- detect missing custom fields (cost center/GL) that affect approval paths, and  
- propose compliant bundles from standards lists. citeturn16view0turn13view0turn14view5turn20view0  

**Document tracing across punchout + EDI flows**  
The E‑Procurement Guide defines a 7-step punchout process invoking EDI 850 and EDI 810. The procurement integration page lists additional EDI docs (856 ASN, 855 ack, 860 PO change, etc.). A procurement agent can maintain state across these transitions and answer: “Where exactly is my order stuck, and who owns the next action?” citeturn18view1turn26view3turn26view4  

**Order status + tracking clarity**  
Insight already exposes shipment tracking and hyperlinks carrier tracking systems, and provides ASNs and portal tracking fields. A tool-using agent can unify status: “what shipped,” “what is pending,” “what is backordered,” and “what changed.” citeturn15view1turn22view4turn15view3turn22view5  

**Renewals intelligence and proactive outreach**  
Renewals Hub is described as a “single pane of glass,” with days-to-renewal visibility and advance notifications. That is a natural substrate for proactive alerts, renewal quote generation, and “renewal risk” explanations. citeturn17view2turn16view5  

**Payments support with reduced friction**  
Invoice payments route to a landing page, then either an account login path or guest payment; the logged-in path uses PNC Payer Express. An agent can:  
- guide users to the correct path (guest vs login),  
- explain processing/settlement expectations, and  
- validate whether an invoice was already paid (the guide claims duplicate-payment prevention and payment history). citeturn18view2turn16view6  

### Recommended agent “capability layers” mapped to Microsoft agent patterns

A robust procurement agent should combine:

- **Grounded retrieval** for accurate answers using Insight KB and PDFs (RAG). Microsoft Foundry documentation describes retrieval‑augmented generation as grounding model outputs on indexed enterprise content. citeturn23search5  
- **Agentic retrieval** for complex procurement questions that require multi-hop decomposition (e.g., “compare punchout vs hosted catalog vs Service Bridge for a multi-country org”). Azure AI Search describes agentic retrieval as a multi-query pipeline that breaks complex questions into focused subqueries. citeturn23search9turn23search13  
- **Tool/function calling** to perform actions (fetch order status, invoice status, renewal quote state; open a ticket; generate a report). Azure OpenAI function calling guidance provides the canonical tool-calling loop. citeturn23search0turn23search12  
- **Enterprise connectors** to integrate Insight APIs into existing platforms. Microsoft’s custom connectors overview frames custom connectors as wrappers around REST APIs for Power Automate/Power Apps/Logic Apps/Copilot Studio. citeturn23search2  
- **Teams delivery option** for procurement teams operating inside Microsoft 365. Teams bot guidance describes bots/agents as text-based apps that can answer questions and perform tasks. citeturn23search3turn23search7  

---

## Knowledge base schema and AI agent design for Insight procurement

### Structured knowledge base schema proposal

The schema below is designed to support:
- **service discovery** (what Insight offers),
- **workflow guidance** (how to do it),
- **integration troubleshooting** (where it breaks),
- **tool execution** (order/invoice/status calls),
- **FAQ coverage** (payments, hosted catalog, security, supported browsers).

```json
{
  "service": {
    "service_id": "string",
    "name": "string",
    "category": [
      "procurement_operations",
      "eprocurement_platform",
      "integration",
      "service_management",
      "payments",
      "renewals",
      "reporting"
    ],
    "description": "string",
    "who_its_for": ["end_user", "approver", "procurement_admin", "it_admin", "ap_ar"],
    "channels": ["insight_portal", "customer_erp", "third_party_network", "servicenow", "email", "phone"],
    "key_features": ["string"],
    "prerequisites": {
      "requires_account": "boolean",
      "requires_servicenow": "boolean",
      "requires_edi": "boolean",
      "requires_third_party_provider": "boolean"
    },
    "integration_points": ["sap_erp", "servicenow_apis", "edi_x12", "cxml", "oci", "x_cbl", "api", "payment_gateway"],
    "source_refs": ["string"]
  },
  "workflow": {
    "workflow_id": "string",
    "name": "string",
    "goal": "string",
    "steps": [
      { "step": 1, "instruction": "string", "user_action": true }
    ],
    "inputs": [
      { "slot": "po_number", "required": false },
      { "slot": "invoice_number", "required": false },
      { "slot": "cost_center", "required": false },
      { "slot": "servicenow_instance", "required": false }
    ],
    "outputs": ["string"],
    "failure_modes": [
      {
        "symptom": "string",
        "likely_causes": ["string"],
        "diagnostics_to_collect": ["string"],
        "next_actions": ["string"]
      }
    ],
    "source_refs": ["string"]
  },
  "integration_profile": {
    "integration_id": "string",
    "modality": ["punchout_roundtrip", "edi_b2b", "hosted_catalog", "servicenow_service_bridge", "portal_native"],
    "supported_standards": ["EDI_X12", "cXML", "OCI", "XML", "xCBL"],
    "supported_documents": ["850", "810", "855", "856", "860", "997"],
    "transport": ["AS2", "FTP", "VAN", "HTTPS", "SFTP", "OpenText"],
    "supported_systems_examples": ["string"],
    "sla_or_timing_notes": ["string"],
    "source_refs": ["string"]
  },
  "intent": {
    "intent_id": "string",
    "name": "string",
    "utterance_examples": ["string"],
    "primary_service_id": "string",
    "primary_workflow_id": "string",
    "required_slots": ["string"],
    "tool_actions": [
      {
        "tool": "order_status",
        "args_schema": { "po_number": "string" }
      }
    ]
  },
  "faq": {
    "faq_id": "string",
    "question": "string",
    "answer": "string",
    "tags": ["payments", "edi", "servicenow", "hosted_catalog", "security"],
    "source_refs": ["string"]
  }
}
```

### Canonical user intents derived from Insight’s workflow surfaces

The following intents map directly to documented workflows and reduce hallucination risk:

- **“How does punchout ordering work end-to-end?”** (steps + EDI docs) citeturn18view1  
- **“What integration formats do you support?”** (EDI/XML/cXML/OCI/xCBL/API) citeturn26view0turn18view0  
- **“Can you integrate with ServiceNow? What APIs exist?”** citeturn26view4turn18view5  
- **“How do I pay an invoice?”** (invoice link → login vs guest → payment flow) citeturn16view6turn18view2  
- **“What is Renewals Hub and what can it do?”** citeturn17view2  
- **“Where is my order / what shipped / what is pending?”** citeturn15view2turn22view4turn15view3  
- **“Can I change an order that already shipped?”** citeturn22view4turn22view5  
- **“Hosted catalog: how does it work and how current is pricing?”** citeturn25view3turn26view6  
- **“Security posture / supported browsers”** citeturn20view5turn19view6  

### Sample Q&A pairs and dialogue flows for a procurement AI agent

These examples are written as if the agent is grounded on Insight KB + PDFs and able to call tools where available.

**Q: “What procurement integration formats do you support?”**  
A: “Insight describes supporting industry-standard integration formats/methods including EDI, XML, cXML, and API, and also lists OCI and xCBL in its supported integration formats.” citeturn26view0turn26view3turn18view0turn26view4  

**Q: “Walk me through the punchout procurement flow—what documents are involved?”**  
A: “Insight’s guide describes a punchout flow: log in, punchout to your customized catalog, add items to cart, obtain approval, then an EDI 850 purchase order is sent to Insight; Insight fulfills the order; and you receive product and an EDI 810 invoice.” citeturn18view1  

**Q: “We use ServiceNow. What integration options exist and what can be automated?”**  
A: “Insight states it supports ServiceNow integration via four APIs—Order Placement, Order Status, Invoice, and Track—and provides catalog content via flat file for loading into ServiceNow. It also describes Service Bridge as extending procurement catalog items into ServiceNow with minimal coding and allowing visibility into order status and details from within your ServiceNow instance.” citeturn18view5turn16view8turn17view1  

**Q: “How do ASNs work and what will they include?”**  
A: “Insight states the portal displays an order confirmation and sends email confirmation, and sends an ASN email when product ships. The ASN includes product/quantity, bill-to/ship-to, serial number (if applicable), tracking number for proof of delivery, and other PO details captured at order entry.” citeturn15view1turn15view2  

**Workflow dialogue: ‘My order is stuck’ (agentic tracing)**  
User: “My order is stuck—what happened?”  
Agent: “I can help trace it. Which stage are you in: cart/approval, PO sent, shipment, or invoice?” citeturn18view1turn16view0  
User: “I punched out and submitted. Not sure if the PO went through.”  
Agent: “In the punchout flow, after approval an EDI 850 purchase order is sent to Insight. If you have the PO number (or requisition ID), I can help determine whether it’s in ‘PO sent’ vs ‘fulfillment/shipment’.” citeturn18view1turn26view3  
Agent (tool plan): If integrated, call `order_status(po_number)`; if ServiceNow, call ServiceNow Order Status API; if third-party network, request evidence of 997/ack from provider. citeturn18view5turn26view4turn23search0  

**Q: “How do I pay invoices online?”**  
A: “Insight describes a payment flow where the invoice contains a link to a landing page offering two options: log in to your Insight account to complete payment or pay as guest. It supports ACH and debit and lets you pay multiple invoices at once. The logged-in ‘Pay Now’ flow redirects to PNC Payer Express.” citeturn16view6turn18view2  

### Architecture diagram for an agent integrated with Insight’s documented systems

```
User (end user / approver / AP / admin)
  ↔ Channel (Insight.com chat, ServiceNow widget, Teams, portal)
     ↔ Retrieval + Orchestration Layer
        - RAG over Insight KB + PDFs
        - Agentic retrieval for complex queries
        - Policy/role routing (approver vs buyer vs AP)
        - Function calling for actions
           ↙                                 ↘
   Knowledge Index (KB + PDFs)          Tool/API Layer
   - Guides, FAQs, workflows            - ServiceNow: Order Placement/Status/Invoice/Track APIs
   - Integration formats/docs           - EDI/B2B status hooks (where available)
   - Shipping/ASN/returns policies      - Insight portal reporting endpoints (if exposed)
   - Renewals & payments                - Payments deep-link guidance
```

Microsoft’s documented patterns support this composition: function calling for action execution and multi-query agentic retrieval for complex questions. citeturn23search0turn23search9turn23search2turn23search3  

---

## Integration constraints and design recommendations for an Insight procurement AI agent

### Integration realities inferred from Insight’s own documentation

The strongest constraints are not speculative—they are explicit in the guides:

- **SAP‑anchored back office:** Insight states SAP is its internal ERP for account info and order/inventory control, and hosted catalog generation pulls pricing from SAP on a schedule. citeturn14view5turn25view3  
- **ServiceNow is a first-class integration surface:** Service Bridge is positioned as a ServiceNow capability; Insight specifies four ServiceNow APIs and flat-file catalog provisioning. citeturn16view8turn18view5turn26view4  
- **Multiple transport methods and intermediaries:** EDI/B2B often involves third-party providers and additional fees, and transport can be HTTPS, OpenText, AS2, SFTP, or email. citeturn26view4  
- **Payments use an external flow:** logged-in payments route to a PNC Payer Express pop-up; processing times can delay reflection of payment status. citeturn18view2  
- **Security posture is formally described for ordering systems (TLS 1.2, RSA 2048).** citeturn20view5  

### Recommendations for handling complex queries and proactive assistance

These recommendations are framed as *implementation guidance* aligned to Insight’s workflows and Microsoft’s agent patterns.

**Use “object-centric” intent routing**  
Procurement questions rarely map to one page; they map to objects: cart, requisition, approval, PO, shipment, ASN, invoice, renewal quote. The agent should classify requests by object and stage, then retrieve or act accordingly. This aligns to the explicitly documented punchout and ASN lifecycles. citeturn18view1turn15view1  

**Adopt a tool-first architecture for anything that can change**  
Order status, invoice status, renewal status, and payment status should not be answered purely from static documentation. Use function calling to invoke APIs/tools, then ground the response on the returned state. citeturn18view5turn23search0  

**Implement agentic retrieval for multi-part procurement questions**  
For queries like “Compare punchout vs hosted catalog vs Service Bridge for a global org with ServiceNow,” agentic retrieval can decompose into subqueries (integration formats; pricing freshness; governance; implementation timeline; supported docs) and produce a structured comparison. citeturn23search9turn23search5turn18view4  

**Proactive assistance candidates that are “safe” and high value**  
Proactive actions should only trigger when the system can verify state:

- Approvals pending beyond threshold → notify approver/requester (approval routing dashboards + notifications). citeturn16view0turn13view0  
- Renewals approaching → recommend renewal quote request; surface subscriptions with days remaining. citeturn17view2  
- Low COI stock → alert based on inventory report thresholds (Insight mentions low stock alerts in procurement portal contexts). citeturn19view4turn14view7  
- Shipment exceptions → correlate ASN + carrier tracking and summarize. citeturn15view2turn22view4  

**Embed where the work happens**  
Because Insight explicitly supports ServiceNow integration (Service Bridge and APIs), embedding an agent into ServiceNow is a high adoption path for enterprise procurement teams. citeturn16view8turn18view5  

For Microsoft-centric customers, Teams can be a second embedded channel—especially for procurement admins and approvers—using Teams bot/agent frameworks. citeturn23search3turn23search7  

---

### Named organizations and platforms cited by Insight as procurement ecosystem participants

Insight’s own documentation references a broad e‑procurement ecosystem. In addition to SAP and ServiceNow, Insight lists integration compatibility or examples that include: **entity["company","Coupa","procurement software vendor"]**, **entity["company","Oracle","enterprise software vendor"]**, **entity["company","Workday","enterprise software vendor"]**, **entity["company","Tradeshift","b2b commerce platform"]**, **entity["company","Taulia","invoice financing platform"]**, **entity["company","JAGGAER","procurement software vendor"]**, **entity["company","Exostar","supply chain network"]**, **entity["company","ePlus","it solutions provider"]**, **entity["company","Aquiire","procurement software vendor"]**, and **entity["company","Perfect Commerce","procurement software vendor"]** as examples of supported providers/environments. citeturn17view0turn18view0turn26view1turn26view4turn25view5