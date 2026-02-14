# Deep Research Report: Designing an Agentic AI Knowledge Base for Insight.com Procurement and eProcurement Services

## Scope and primary sources

This report synthesizes Insight.com’s procurement and eProcurement ecosystem with the goal of designing a comprehensive, agent-ready concept and knowledge base. The primary extraction targets are the two official PDF guides (Procurement Guide and eProcurement Guide), with supplemental grounding from Insight.com’s Knowledge Base and procurement integration pages, plus Microsoft technical documentation for agent design and integration patterns.

Key Insight-owned source artifacts used:

- Procurement Guide PDF (20 pages). citeturn2view0turn17view0turn17view2turn18view3turn16view7  
- eProcurement Guide PDF (52 pages). citeturn4view0turn13view1turn13view3turn15view2turn14view4turn13view0  
- Insight Knowledge Base articles covering EDI/B2B, ServiceNow Service Bridge, myInsight procurement platform, roles/permissions, approval dashboards, and chat capabilities. citeturn26view0turn20view0turn27view0turn27view2turn21search1turn9view0  
- Procurement integration service page (integration methods, supported formats/docs, 500+ supplier systems). citeturn25view1turn25view0  

Microsoft sources used to anchor agentic AI architecture and integration constraints:

- Agentic retrieval in Azure AI Search (knowledge base object, multi-query pipeline, citations metadata, preview constraints). citeturn22search0turn22search2  
- Function calling and tool orchestration guidance in Azure OpenAI / Foundry. citeturn0search3turn0search1  
- Microsoft 365 Copilot connectors (ingesting line-of-business content into Microsoft Graph). citeturn23search2turn23search3  
- Copilot Studio connector action and SSO limitation notes. citeturn23search4turn23search1  
- Teams bot/agent overview (Teams SDK, MCP, A2A support). citeturn23search0  

Throughout, “Insight” refers to the organization entity["company","Insight Enterprises","fortune 500 solutions integrator"] that operates Insight.com and the described procurement platforms. citeturn10view1turn19view0  

## Procurement Guide PDF extraction and workflow model

The Procurement Guide describes a broad “full procurement lifecycle” centered on enabling large-scale technology acquisition, rollout execution, fulfillment reliability, and post-order operational controls (tracking, invoicing, returns). citeturn0search2turn2view0  

### Upstream procurement enablement

The guide frames several “front-end” procurement services that reduce risk before purchase orders are placed:

- **Product evaluations**: Insight supports evaluation products (including in-stock and non-stock), negotiates directly with manufacturers/publishers, targets delivery within five business days of request, and typically provides a 30-day evaluation period with potential extensions; evaluations do not obligate purchase. citeturn2view0  
- **Product roadmaps and ongoing updates**: Account teams are positioned as the conduit for manufacturer updates and release intelligence. citeturn2view0  
- **Product forecasting**: Forecasting is driven by run-rate review, project-level planning, and market/product trend monitoring, with an explicit emphasis on leveraging manufacturer/publisher relationships for pricing and standardization. citeturn2view0  

### Large-scale rollouts, logistics ownership, and inventory strategy

The guide repeatedly emphasizes end-to-end rollout execution (planning, coordination, scheduling, configuration, logistics, proactive issue resolution). citeturn2view0turn16view5  

Operational controls include:

- **Dedicated project management and coordinators**: The project log concept is explicit, including purchase order numbers, allocation, ordering employee identity, configuration/integration activity, delivery locations, required on-site dates, proof-of-delivery details, and end-user contact info for carrier pre-notification. citeturn2view0turn16view5  
- **Inventory positioning and delivery commitments**: The guide states that Insight can take stocking positions based on forecasts to reduce impact of sudden changes during rollouts. citeturn2view0  
- **Distribution scale and accuracy claims**: The guide describes distribution centers with “over 700,000 square feet” capacity and “$100 million” on-hand inventory, with operational tooling like RF monitoring and bar coding; it claims an average of 143,000 orders shipped monthly with “over 99%” order accuracy. citeturn17view5turn17view6turn17view7  
- **Second sourcing strategy**: The guide describes real-time distributor integration (explicitly naming entity["company","Ingram Micro","technology distributor"] and entity["company","Tech Data","technology distributor"]) to access additional inventory pools beyond Insight-owned distribution centers. citeturn17view5turn17view6  

### Quotes, purchase order consolidation, EDI invoicing, and order visibility

A recurring theme is reducing “soft costs” (administrative burden) by simplifying procurement transactions and enabling traceability.

- **Quotes workflow**: Requests for quotes get responses immediately or within four hours depending on complexity; quotes are valid for 30 days; quotes can be requested via an e-procurement portal or through the account team; users can save carts as quotes, email them, and convert to orders. citeturn17view0turn17view1  
- **Invoice generation and consolidation**: The “normal billing process” is described as invoice generation upon shipment through an overnight batch process, with mailing the next morning; Insight also states support for region/cost-center invoicing approaches and sending invoices through EDI and/or summary billing methods. citeturn17view2turn17view3  
- **Advanced shipment notifications (ASN)**: For online orders, ASNs are sent by default and can be configured (turned off, additional recipients). ASNs include ordered products, quantities, addresses, serial number (if applicable), shipping tracking number for POD, and PO details; ASNs can apply to web and non-web orders. citeturn16view0turn16view5  
- **Order tracking and carrier integration**: Users can sort/orders by invoice number, order date, PO number, ship date, delivery status, serial numbers, and tracking info with direct links to carrier sites. The guide explicitly claims integration of order processing/labeling/tracking systems to major freight carriers so tracking numbers hyperlink into carrier tracking systems. citeturn18view1turn18view3turn18view4  

### Shipping controls, exceptions, and physical pickup

The guide documents several operational constraints and exception-handling patterns relevant to an agent:

- **Order changes**: If an order hasn’t shipped, it can be changed; if shipped, the account team helps obtain a return authorization and place/expedite a corrected order. citeturn18view3turn18view4  
- **Shipping cutoffs and fulfillment targets**: Orders for inventory items placed by 3:00 p.m. Central Time ship same day if no configuration services are needed; later orders ship next business day; the guide describes a claimed “99.998% two-business day delivery rate” for “pick and pack” products. citeturn16view7  
- **Weekend/Saturday delivery limitation**: Saturday delivery is limited, not available online for selection, and requires phone coordination. citeturn18view3  
- **Will call pickup**: Will call is available at a primary distribution center in entity["city","Hanover Park","Illinois, US"] with described pickup windows and processing timelines. citeturn18view3  
- **Signature required**: Deliveries are configured not to be left without signature, with alternate delivery location possible. citeturn18view3  
- **Major parcel carriers referenced**: Direct links to carrier sites are described, including examples like entity["company","FedEx","parcel delivery company"] and entity["company","UPS","parcel delivery company"]. citeturn18view1turn18view3  

## eProcurement Guide PDF extraction and workflow model

The eProcurement Guide positions Insight.com itself as a customizable e-procurement platform: consolidating procurement tools, enabling governance/standards, automating approvals, and integrating with external procurement systems. citeturn3view0turn14view4  

### Platform positioning and core value proposition

Core positioning claims include:

- Buyers get near real-time product information, availability, and custom pricing.
- Integrations reduce purchasing time and increase order accuracy.
- The platform supports configurable approval routing, standardization (company standards lists), and reporting visibility across IT lifecycle (including renewals and warranties). citeturn14view4turn4view0  

### Procurement controls: catalogs, guided purchasing, standards, and custom checkout data

The guide details specific “tools” that are critical for an AI agent to explain and help users navigate:

- **Custom catalogs/custom pricing & “company standards”**: Emphasis on curated, pre-approved product pools and standards lists including compatible accessories, intended to improve speed/accuracy and reduce off-standard purchases. citeturn14view4turn4view0  
- **Guided purchasing**: The site can “walk” employees through complementary products/services while maintaining standards and control, including custom bundles and customized descriptions intended to reduce support calls/returns. citeturn4view0turn14view4  
- **Software license agreement integration**: License agreements can be integrated into the catalog, with visibility into expiration dates and contractual details, and pricing defaulting to “best price” based on contract context. citeturn4view0  
- **Custom order metadata (“SmartTracker”/custom data)**: The guide describes capturing custom data at checkout (examples include cost center/department/GL codes), validating formats, and using that data to drive approval paths and reconciliation. citeturn4view0  

### Automated approval routing and dashboards

Approval routing is a major theme and translates directly into high-value agent intents:

- “Highly configurable rules” based on chain of command, currency value tiers, and wildcard rules like department/cost center.
- Real-time status visibility for requestors and approvers (dashboards) plus configurable email notification schedules. citeturn4view0turn14view4  

This is corroborated and operationalized in Knowledge Base articles that describe approval dashboards as a configurable dashboard widget, with actions like approve/deny/flag-under-review and requestor abilities like canceling a request. citeturn21search1turn27view1  

### Integration points and security posture called out in the guide

The guide explicitly describes both breadth of integration methods and specific enterprise platforms:

- Standard formats/methods: cXML, API, EDI, plus other B2B variants (OCI, xCBL). citeturn14view4turn4view0  
- Mentioned e-procurement providers included entity["company","ServiceNow","workflow software company"], plus other “leading providers” (named in the guide) across ERP/procurement suites. citeturn14view4  
- Insight’s internal ERP is identified as entity["company","SAP","enterprise software company"] for client account management, order entry, and inventory control functions. citeturn4view0  
- Data security is described as being provided “through an iPaaS cloud integration platform.” citeturn4view0  

### B2B implementation timelines

Implementation timelines are expressed in tiers:

- “Automation” in ~2 weeks (credentials exchange, connectivity test, PO/Invoice testing).
- New client implementation in ~6 weeks (including client site development for custom catalog/standards, plus PO/invoice testing).
- New vendor in ~8 weeks (including BA gathering vendor requirements). citeturn13view0turn13view1  

The FAQ section also states: full B2B implementations are typically 6–8 weeks (site config + PO/invoicing map creation + testing), while a faster “basic punchout with basic map” can be under 2 weeks for low volume transactions. citeturn13view0turn14view4  

### ServiceNow Service Bridge procurement channel

A standout integration is “Service Bridge,” described as a ServiceNow capability used by Insight to deliver an integrated product ordering experience and support sustainability/device lifecycle requests:

- Extends procurement catalog items “directly into” a client’s ServiceNow platform with minimal coding.
- Eliminates toggling between platforms and provides order status visibility within the ServiceNow instance.
- Supports “remote catalog” patterns: tailored catalog, centralized access, direct ordering and fulfillment, entitlement-aware catalog visibility. citeturn13view1turn13view0  

The Knowledge Base overview page for ServiceNow Service Bridge reinforces that it’s designed to keep ordering and sustainability requests “within your ServiceNow platform,” including order updates and device exchange services. citeturn20view0  

### Renewals Hub

The guide describes “Renewals Hub” as an interface integrated into the web journey to support self-service renewals:

- Users can request/view/convert renewal quotes.
- Provides notifications of upcoming renewals.
- Emphasizes a “single pane of glass” view of subscriptions/warranties near renewal to improve forecasting and reduce overlooked renewals risk. citeturn13view1turn12view1  

### Online invoice payments and downstream payment platform

The online payments flow is clearly specified and is highly agent-automatable:

- Invoices include a link sending users to a landing page to either log in or pay as guest.
- Supports ACH and debit; can save payment info; can pay multiple invoices at once; supports short-pay adjustments.
- “Pay Now” redirects into entity["company","PNC","us bank"] Payer Express in a pop-up window.
- Paying as guest requires account number and ZIP; credit card payment is “by approval only”; Pay Now can be disabled via roles/permissions; processing time is described as 2–3 business days. citeturn15view0turn15view2  

### Microsoft CSP workflow and systems

The guide includes a deep section on “Microsoft CSP Product Features on CCX,” documenting specific integration points tied to Microsoft partner systems and Insight back-office systems:

- CSP product/pricing catalog support includes multiple licensing constructs and global categorization.
- Customer sync flows: upload of CSP customers from SAP ERP; synchronization from Partner Center into CCX with subscriptions; batch-mode sync into CCX.
- User management: secure access, SSO compatibility with Insight.com, tenant switching, agreement acceptance tracking, and GDAP creation/verification. citeturn13view3turn4view0  

### Security, browser support, and global language coverage

Security: ordering systems use TLS 1.2 with RSA 2048-bit key, with additional options for B2B-related communications depending on client needs. citeturn14view3turn14view4  

Browser compatibility: all current browsers are compatible, with Internet Explorer guidance (IE 10+). citeturn14view4  

## Insight.com Knowledge Base and current chatbot presence

### Knowledge Base structure relevant to procurement

Insight’s Knowledge Base acts as the canonical public FAQ library for procurement portal usage (roles/permissions, approvals, dashboards, procurement portal concepts) and systems integration topics (EDI/B2B, Service Bridge). citeturn27view0turn27view2turn21search8turn26view0turn20view0  

Examples of operationally important KB content an agent should ingest as “first-class” knowledge objects:

- **Roles & permissions model**: Administrators can choose preset roles and customize permissions (80–100+ permissions mentioned), with preset roles including Accounts Payable, Administrator, Limited Buyer, Power User, Quote Only, Reporting Administrator, Standard User. citeturn27view2turn21search0  
- **Approval dashboards**: Dashboard widget for approvers/requestors, with workgroup filtering and actions (approve/deny/under review/cancel). citeturn27view1turn21search1  
- **Procurement platform overview**: Positions myInsight as a single source for procurement workflows, dashboards (orders, invoices, spend), reporting, and account customization; explicitly claims integration with “more than 500 supplier systems.” citeturn27view0turn25view1  

### Chatbot / “Nia” investigation result

The provided Knowledge Base landing page does not visibly expose the chatbot brand/name in static text extraction, but Insight’s own Knowledge Base includes a dedicated article describing its site chat capabilities. citeturn1view2turn9view0  

Current, explicitly documented behavior (from Insight’s KB article):

- A virtual agent called “Get Insight” is available 24/7.
- It is powered by InsightGPT (an internal generative AI platform) and entity["company","Drift","conversational marketing platform"].
- The virtual agent either routes users to specialists or provides a Knowledge Base article to fulfill the request.
- Live specialists are available during stated business hours (6 a.m. to 5 p.m., entity["state","Arizona","us state"] time), with “leave a message” fallback outside hours.
- Supported chat features include session conversation history and file attachments. citeturn9view0  

Regarding the specific name “Nia”: I did not find “Nia” in the accessible HTML text of the referenced pages; Insight’s current documented branding is “Get Insight.” citeturn9view0turn1view2 If “Nia” is a UI label presently visible in the live widget, it is likely injected dynamically and not reflected in the crawled text; verification would require a live, interactive capture not available through the current extraction method.

Historical signal (partial): An older Insight press release describes prior use of entity["company","Oracle","enterprise software company"] Service Cloud and Oracle Virtual Assistant, and references a named conversational agent (“Emily Grant”), indicating the chat stack has evolved over time. citeturn7search2  

## Likely technology stack and integration constraints

This section consolidates “hard signals” from the guides and Knowledge Base into a plausible integration surface map for an AI agent.

### Core back-office and exchange layers

- **ERP**: SAP is explicitly named as Insight’s internal ERP supporting client account management, order entry, and inventory control. citeturn4view0turn26view0  
- **Integration middleware / iPaaS**: eProcurement Guide states the procurement platform’s data security is provided through an “iPaaS cloud integration platform,” implying centralized integration governance and secure brokering rather than point-to-point scripting. citeturn4view0  
- **B2B translation intermediates**: The EDI/B2B article describes a translator that recognizes client credentials, then translates the order to an Intermediate Document (IDoc) delivered into SAP—indicating canonical transformation pipelines and structured credentials-based routing. citeturn26view0  

### Integration formats, documents, and system-of-record boundaries

Across the eProcurement Guide, EDI/B2B article, and procurement integration service page, the supported integration formats and documents are described consistently:

- **Formats/methods**: EDI, XML, cXML, and API are listed as industry-standard integration methods; OCI and xCBL appear in integration format lists. citeturn25view1turn26view0turn14view4  
- **EDI transport**: The procurement integration page explicitly cites EDI transactions via AS2, FTP, or VAN. citeturn25view1  
- **EDI transaction types**: The procurement integration page lists 850 (PO), 810 (Invoice), 855 (PO Acknowledgement), 856 (Advance Ship Notice), plus additional docs like 860 (PO Change) and 997 (Functional Ack). citeturn25view1turn25view3  
- **API limits**: The EDI/B2B KB article notes a critical constraint: Insight only supports “Order Create” and “Order Status” with its API at the time of writing and does not allow an API search connection into its database. citeturn26view0  

For an AI agent, that “no API search” boundary is foundational: the agent should not promise real-time catalog search via API unless a separate, sanctioned endpoint exists.

### Punchout and hosted catalog workflows (integration canonical paths)

The EDI/B2B knowledge base article gives the cleanest, step-by-step punchout/hosted catalog definitions:

**Punchout catalog** (round-trip):

1. External procurement system launches punchout → user is in Insight.com context to search parts, apply company standards, and load quote history.
2. Cart is returned to the client system/third-party procurement system for approvals.
3. After approvals, PO is created and transmitted electronically using cXML or X12 EDI.
4. Translator receives transmission, translates to IDoc, delivers to SAP. citeturn26view0  

**Hosted catalog**:

- Limited to 30K parts or fewer; cannot provide entire product list.
- Insight pulls product info/pricing from SAP on a scheduled cadence (weekly/bi-monthly/monthly), transforms into client template, delivers for import.
- A stated drawback is that hosted catalog pricing may not be up-to-date because updates may only occur once per week. citeturn26view0  

### Microsoft ecosystem alignment and constraints

Insight has strong documented adoption of Microsoft AI platforms and internal AI tooling:

- Insight states it collaborated with entity["company","Microsoft","technology company"] to create an internal AI service (“Insight GPT”), built an internally protected GPT model with a Power App front end, and accessed Microsoft Azure OpenAI early. citeturn19view0turn19view1  
- An investor-relations press release describes InsightGPT as a “private version of Microsoft Azure OpenAI,” used to support widespread internal GenAI adoption. citeturn10view1turn9view0  

From an AI agent integration standpoint, this makes the Microsoft-native path (Azure OpenAI + Azure AI Search + Teams/Copilot surfaces) highly plausible and culturally aligned.

Key Microsoft constraints/opportunities relevant to the agent:

- **Agentic retrieval for RAG**: Azure AI Search offers agentic retrieval (multi-query query planning + parallel retrieval + reranking + structured response with grounding + citations metadata) for complex questions, explicitly designed for “chat and copilot apps” and agent workflows. citeturn22search0turn22search2  
- **Tool execution governance**: Azure OpenAI function calling patterns emphasize that models can suggest tool calls but the application executes them, keeping developers in control; guidance includes adding confirmation steps for actions. citeturn0search3turn0search1  
- **Teams agent surface**: Teams SDK supports MCP and agent-to-agent communication, positioning Microsoft Teams as a practical enterprise channel for a procurement agent. citeturn23search0  
- **Microsoft 365 Copilot connectors**: Copilot connectors ingest unstructured line-of-business data into Microsoft Graph so Microsoft 365 Copilot can reason over enterprise content; connectors also power Microsoft Search and related experiences. citeturn23search2turn23search3  
- **Copilot Studio connector constraints**: Copilot Studio agents can use connectors with user or maker-provided credentials, but there are explicit limitations—e.g., SSO not supported for connectors when deploying to Teams with custom Active Directory authentication (users may have to authenticate per connector). citeturn23search4turn23search1  

## Knowledge base schema, agentic AI opportunities, and recommended agent design

### Comparison table: Procurement Guide vs eProcurement Guide and AI leverage points

| Dimension | Procurement Guide (operational procurement lifecycle) | eProcurement Guide (portal + integration operating model) | High-leverage agentic AI opportunities |
|---|---|---|---|
| Primary focus | Rollouts, logistics, inventory resiliency, fulfillment, tracking, shipping policy, invoicing methods citeturn2view0turn18view3 | Portal features (standards, guided purchasing), approvals, integrations, renewals, online payment flows, ServiceNow channel citeturn14view4turn13view1turn15view2 | Cross-surface intent routing: “What are you trying to do?” → pick the correct channel (portal vs punchout vs ServiceNow vs EDI) and lead user through steps with minimal back-and-forth |
| Quote-to-order | Quotes responsive in ≤4 hours (complexity-dependent), quote valid 30 days; cart-to-quote-to-order conversion citeturn17view0 | Quote history surfaced in punchout flow; Renewals Hub is quote-centric for renewals citeturn26view0turn13view1 | “Quote concierge”: retrieve quote IDs, explain validity windows, auto-build an “order-ready” checklist (approvals, shipping constraints, cost center fields) |
| Approvals | Mentioned indirectly as part of client process (cart returns to client system in punchout) citeturn26view0 | Approval routing is a core feature; dashboards + email reminders; KB has step-by-step dashboard guidance citeturn14view4turn21search1turn27view1 | Multi-agent workflow: (1) requestor copilot for request composition, (2) approver copilot for risk/policy checks, (3) procurement admin copilot for routing rules/permissions |
| Integration | EDI invoicing supported; carrier tracking integration; distributor sourcing integration citeturn17view2turn18view1turn17view5 | Explicit procurement integration formats (cXML/API/EDI/OCI/xCBL), iPaaS security posture, ServiceNow Service Bridge, CSP/Partner Center sync citeturn14view4turn13view1turn13view3 | “Integration recommender”: guided Q&A that maps client environment to required documents (850/810/856 etc), lead times (2–8 weeks), and testing steps |
| Payments | Traditional invoicing described; POD and tracking available in portal citeturn17view2turn16view5 | Online payments with log-in vs guest split; PNC Payer Express redirect; ACH/debit; role-based enablement citeturn15view2 | Agent-assisted payment readiness: explain SSO vs guest, eligible methods (ACH/debit), prevent double-pay, provide “why Pay Now is disabled” diagnostics (role/permissions) |
| Renewals | Not central | Renewals Hub “single pane of glass,” proactive renewal notifications citeturn13view1turn12view1 | Proactive renewal agent: upcoming renewals digest, quote request automation, variance detection vs prior year spend |

### Proposed structured knowledge base schema for an agent

A procurement agent performs best when content is normalized into “answerable units” with explicit workflows, constraints, and tool hooks. Below is a schema designed to support both RAG grounding and deterministic tool execution.

```json
{
  "kb_object": {
    "id": "string",
    "type": "service | feature | workflow | integration | policy | faq | ui_element | report | role | permission | glossary",
    "title": "string",
    "summary": "string",
    "audience": ["buyer", "approver", "accounts_payable", "procurement_admin", "it_admin", "integration_engineer", "sales_rep"],
    "channels": ["insight_portal", "punchout", "hosted_catalog", "edi_b2b", "servicenow_service_bridge", "chat_virtual_agent"],
    "regions": ["global", "us", "canada", "emea", "apac"],
    "source": {
      "source_type": "pdf | knowledge_base_article | service_page",
      "source_ref": "citation-key-or-url-in-your-system",
      "last_verified": "YYYY-MM-DD"
    },
    "workflow": {
      "trigger_intents": ["string"],
      "prerequisites": ["string"],
      "steps": [
        {
          "step_id": "string",
          "user_action": "string",
          "system_action": "string",
          "decision_points": [
            {
              "question": "string",
              "options": ["string"],
              "routes_to": ["kb_object_id"]
            }
          ],
          "artifacts": [
            {"artifact_type": "po | invoice | asn | idoc | quote | report", "fields": ["string"]}
          ]
        }
      ],
      "exceptions": [
        {"condition": "string", "resolution": "string", "escalation": "chat | phone | ticket | account_team"}
      ]
    },
    "integration": {
      "methods": ["cxml", "edi_x12", "xml", "api", "oci", "xcbl", "flat_file_sftp"],
      "supported_documents": ["850", "810", "855", "856", "860", "997"],
      "constraints": ["string"],
      "estimated_timeline": {"min_weeks": 0, "max_weeks": 0},
      "testing_checklist": ["string"]
    },
    "security": {
      "transport": ["tls_1_2"],
      "notes": ["string"]
    },
    "tool_hooks": [
      {
        "tool_name": "get_order_status | create_order | get_invoice_status | get_tracking | request_quote | renewals_quote_request",
        "required_user_context": ["account_id", "role", "po_number"],
        "confirmation_required": true
      }
    ],
    "faq": [{"q": "string", "a": "string"}],
    "related": ["kb_object_id"]
  }
}
```

This structure aligns with Microsoft’s emphasis on agentic retrieval producing structured grounding (query plan + citations) and the need to keep execution tool calls under application control. citeturn22search0turn0search3  

### Recommended agent architecture for Insight procurement use cases

A practical, Microsoft-aligned reference architecture:

```mermaid
flowchart LR
  U["User (buyer/approver/AP)"] --> C["Agent UI (Insight chat / portal widget / Teams / ServiceNow)"]
  C --> R["Retrieval layer (KB + PDFs + policies)"]
  R --> S["Answer synthesis (LLM)"]
  C -->|tool calls| T["Tool router (approved actions)"]
  T --> I1["Insight systems (order/invoice/tracking APIs where permitted)"]
  T --> I2["Integration layer (EDI/cXML/iPaaS workflows)"]
  T --> I3["ServiceNow channel (Service Bridge / Service Connector)"]
  S --> C
```

- Use **Azure AI Search agentic retrieval** to break down complex procurement questions (multi-ask queries like “set up punchout + approval routing + which EDI docs do we need + timeline”) into subqueries over PDFs/KB articles, returning grounding plus citations metadata. citeturn22search0turn22search1  
- Use **Azure OpenAI function calling** (tools) for controlled execution: order status lookup, invoice status lookup, generating “implementation checklist” artifacts, opening tickets, or producing prefilled forms. citeturn0search3turn0search1  
- Deploy the agent into **Microsoft Teams** (Teams SDK) for enterprise accessibility, or into Insight’s existing site chat as an upgraded capability, consistent with Insight’s current deployment of a generative-AI-powered virtual agent. citeturn23search0turn9view0  

### High-impact agentic AI opportunities mapped to Insight’s documented workflows

#### Procurement integration concierge (punchout vs hosted vs EDI/B2B vs ServiceNow)

Because Insight supports multiple procurement “entry points,” users often get stuck at the decision boundary. The agent should:

- Ask a small set of discriminating questions (client procurement suite, desired automation scope, need for approvals, catalog breadth, frequency of price change).
- Output a recommended integration path:
  - Punchout for dynamic catalog + approvals in client system (round trip). citeturn26view0  
  - Hosted catalog for curated lists (accepting pricing staleness risk). citeturn26view0  
  - EDI for document automation (850/810/855/856/860/997 etc). citeturn25view1turn26view0  
  - ServiceNow Service Bridge if the client’s process lives in ServiceNow and they want “no context switching.” citeturn13view1turn20view0  

Agentic enhancements:

- Auto-generate a **statement of work checklist**: credentials exchange, connectivity testing, mapping requirements, PO/invoice testing, timeline expectations (2–8 weeks). citeturn13view0turn14view4  
- Produce “document map guidance” (what’s needed for PO/ASN/Invoice automation) from the EDI doc list. citeturn25view1  

#### Approval routing + roles/permissions copilot

The agent should support three roles: requestor, approver, and procurement admin.

- **Requestor mode**: Guide the user through creating a compliant requisition: choose company standards, capture required custom fields (cost center/GL), and submit for approval. citeturn4view0turn14view4  
- **Approver mode**: Summarize what’s being requested (items, spend tier, policy alignment) and provide safe actions: approve/deny/under review, consistent with dashboard capabilities. citeturn21search1turn27view1  
- **Admin mode**: Explain preset roles vs custom roles, and troubleshoot missing permissions (“why can’t I see Pay Now?” “Why can’t I access requisition history?”). citeturn27view2turn15view2  

#### Order, shipment, and exception resolution agent

Based on the Procurement Guide, users can see detailed tracking and POD data; the agent can automate interpretation:

- “Where is my order?” → ask for PO/order/invoice number, then explain status, ship date, tracking link availability, what an ASN contains, and what can/can’t be changed after shipment. citeturn18view1turn16view0turn18view3  
- “Can I change delivery date / address?” → explain constraints (must be before shipment; otherwise return authorization flow). citeturn18view3  
- “Can you do Saturday delivery / will call?” → explain limited Saturday delivery and necessity of phone coordination; explain will call availability and constraints. citeturn18view3  

#### Invoice payment assistant with policy guardrails

Given the explicit PNC redirect flow, the agent can reduce friction:

- Detect whether the user has an Insight.com account, whether they can use SSO, and whether their role has Pay Now enabled.
- Explain debit vs ACH, multi-invoice payment, recurring payment limitations for guest payers, and 2–3 business day processing times. citeturn15view2turn15view0  

#### Renewals orchestration agent

The agent can use Renewals Hub semantics:

- Alert users to upcoming renewals and help them request renewal quotes.
- Provide spend forecasting rollups and “what changes from last renewal” deltas (if data access is available).
- Pre-stage approvals aligned to approval routing rules. citeturn13view1turn12view1turn14view4  

### Sample Q&A pairs and dialogue flows for the agent

Below are example “agent-ready” interactions (written to be grounded in the extracted content and to drive the conversation toward actionable outcomes).

**Integration selection (punchout vs hosted)**
- **User:** “Should we do punchout or a hosted catalog?”
- **Agent:** “Are you trying to keep approvals in your procurement system and send a cart back for approval (punchout/round-trip), or do you prefer importing a limited catalog file into your system (hosted catalog)? Hosted catalogs are typically limited (e.g., up to ~30K parts) and pricing may update on a weekly cadence, while punchout lets you shop in Insight context and return the cart for approvals.” citeturn26view0  
  - **Agent follow-up (agentic):** “Which system are you using (e.g., ServiceNow, Coupa) and do you want PO/ASN/Invoice automation end-to-end? That affects implementation timeline.” citeturn13view0turn14view4  

**EDI requirements**
- **User:** “What EDI documents do we need for full automation?”
- **Agent:** “For full transaction automation, organizations commonly use EDI purchase orders (850), invoices (810), purchase order acknowledgements (855), and advanced ship notices (856). Some integrations also use purchase order changes (860) and functional acknowledgements (997).” citeturn25view1turn25view3  
  - **Agent:** “Do you also need payment orders (820) or price catalogs (832)?” citeturn25view1  

**Approval routing troubleshooting**
- **User:** “Approvals aren’t showing on my dashboard.”
- **Agent:** “Are you logged into myInsight and on the Dashboard page? Approval workflows must be enabled in dashboard settings (gear icon), and you may need to select the correct workgroup to see assigned approvals.” citeturn27view1turn21search1  
  - **Agent:** “If you still don’t see it, it may be role/permission related—do you know which role you’ve been assigned (Administrator, Power User, Standard User, etc.)?” citeturn27view2turn21search0  

**Pay Now troubleshooting**
- **User:** “Why is ‘Pay Now’ disabled?”
- **Agent:** “Pay Now access is granted by user permissions, not strictly by account. It can be turned off via roles and permissions. Also, if someone is using a ‘Login As’ feature, Pay Now may be disabled in that mode.” citeturn15view2  
  - **Agent:** “If you tell me your role (or if you can see Roles & Permissions in Administration), I can point you to the exact permission category to check.” citeturn27view2  

**Invoice payment flow**
- **User:** “How do I pay an invoice online without an account?”
- **Agent:** “You can use the invoice link to reach a landing page and choose ‘pay as guest.’ That flow redirects to PNC Payer Express in a pop-up, where you enter your account number and ZIP code. Guest payments support ACH and debit, and you can pay multiple invoices on the payment site, but guest pay typically doesn’t support recurring payments.” citeturn15view2  

**Order change policy**
- **User:** “Can I change my order?”
- **Agent:** “If it hasn’t shipped, it can be changed. If it already shipped, the path is typically a return authorization for the shipped item plus placing a corrected order (which can be expedited if needed).” citeturn18view3  

**ASN meaning**
- **User:** “What’s an ASN and what does it include?”
- **Agent:** “An ASN (advanced shipment notification) is sent when product ships. It can include items ordered, quantities, bill-to/ship-to addresses, serial numbers when applicable, and tracking numbers used for proof of delivery. Online orders receive ASNs by default, and additional recipients can be added.” citeturn16view0turn16view5  

**ServiceNow procurement channel**
- **User:** “Can we order from inside ServiceNow?”
- **Agent:** “Yes—Insight describes a ServiceNow Service Bridge-based capability that can extend catalog items into your ServiceNow instance with minimal coding, so users can purchase and track status without switching platforms. It also supports sustainability/device lifecycle-related requests.” citeturn13view1turn20view0  

### Recommendations for handling complex queries and proactive assistance

#### Complex query handling

Adopt an “intent decomposition + constraints capture” pattern:

- Use an agentic retrieval pipeline to decompose multi-part requests into subqueries over the PDFs/KB, producing a structured plan and grounded answer. citeturn22search0turn22search1  
- Run a **two-pass interaction**:
  1. Clarify missing variables needed to choose the correct workflow (e.g., punchout vs hosted; desired EDI docs; whether ServiceNow is used; required approval chain variables). citeturn26view0turn14view4turn13view0  
  2. Deliver an implementation-ready “next actions” artifact (checklist, timeline estimate, test plan).

#### Proactive assistance

Proactive behaviors should map to verified system signals:

- **Approval reminders**: The platform already has configurable email reminders for approval routing; the agent can complement that by generating summaries of what’s waiting and why. citeturn14view4turn27view1  
- **Renewals watchlist**: Use Renewals Hub “days remaining” concept to produce a renewal digest and pre-build quote requests. citeturn13view1turn12view1  
- **Shipment exception prediction**: Use ASN + carrier integration signals to proactively detect late deliveries or split shipments and explain implications (e.g., multiple invoices when partial shipments occur). citeturn16view5turn16view7  

#### Integration with existing Insight systems

Given the documented boundaries, the agent should integrate via:

- **Approved APIs** only for the explicitly supported functions (order placement/status/tracking/invoice status for ServiceNow integration; order create/status for generic API constraints). citeturn26view0turn14view4  
- **EDI/B2B workflows** for transaction automation, with the agent producing mapping/testing guidance rather than “executing” EDI. citeturn25view1turn26view0  
- **ServiceNow Service Bridge/Connector plugin model**: treat as a native channel; agent can operate inside ServiceNow context and route tasks appropriately. citeturn13view1turn13view1  

For a Microsoft-centric deployment option:

- Surface core knowledge through **Microsoft 365 Copilot connectors** (ingesting procurement KB and guide content into Microsoft Graph) to support employee-facing procurement help inside M365 search/coplay experiences. citeturn23search2turn23search3  
- If using Copilot Studio connectors, explicitly design around stated connector authentication and SSO constraints in Teams deployments. citeturn23search4  

#### Control and safety recommendations for agentic actions

Implement explicit “commit points” for any action that changes state (submission, payment, approvals). Microsoft’s function calling guidance reinforces that the app controls execution (not the model), and recommends user confirmation for impactful actions. citeturn0search3turn0search1  

---

This report’s extraction and schema design are intended to be directly convertible into an agent-ready corpus (chunked PDFs + normalized KB objects + workflow graphs) and deployed via either Insight’s existing “Get Insight” chat surface or Microsoft enterprise channels (Teams/Copilot), aligned to Insight’s publicly documented stack and procurement integration capabilities. citeturn9view0turn22search0turn23search0turn25view1