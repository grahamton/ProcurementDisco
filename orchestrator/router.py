import json
import os
import re
from retrieval.engine import RetrievalEngine
from retrieval.packer import pack_citations, pack_context
from tools.router import ToolRouter


def _parse_scalar(value):
    value = value.strip()
    if value.startswith("[") or value.startswith("{"):
        return json.loads(value)
    if value in ("true", "false"):
        return value == "true"
    if value.startswith("\"") and value.endswith("\""):
        return value[1:-1]
    try:
        if "." in value:
            return float(value)
        return int(value)
    except ValueError:
        return value


def load_yaml_stub(path):
    root = {}
    stack = [(0, root)]
    with open(path, "r", encoding="utf-8") as handle:
        for raw_line in handle:
            if not raw_line.strip() or raw_line.lstrip().startswith("#"):
                continue
            indent = len(raw_line) - len(raw_line.lstrip(" "))
            line = raw_line.strip()
            if ":" not in line:
                continue
            key, value = line.split(":", 1)
            while stack and indent < stack[-1][0]:
                stack.pop()
            current = stack[-1][1]
            if value.strip() == "":
                current[key] = {}
                stack.append((indent + 2, current[key]))
            else:
                current[key] = _parse_scalar(value)
    return root


class Orchestrator:
    def __init__(self, base_path):
        self.base_path = base_path
        self.intents = self._load_intents()
        self.policy = load_yaml_stub(os.path.join(base_path, "orchestrator", "routing_policy.yaml"))
        self.retrieval = RetrievalEngine(os.path.join(base_path, "kb_objects"))
        self.tools = ToolRouter(os.path.join(base_path, "tools", "audit.log"))

    def _load_intents(self):
        path = os.path.join(self.base_path, "orchestrator", "intents.seed.json")
        with open(path, "r", encoding="utf-8") as handle:
            return json.load(handle)

    def _classify_intent(self, prompt):
        prompt_lower = prompt.lower()
        keyword_map = {
            "integration_path_select": ["integration", "punchout", "hosted catalog", "edi", "servicenow"],
            "punchout_end_to_end": ["punchout", "round trip", "round-trip"],
            "hosted_catalog_limits": ["hosted catalog", "catalog limit", "pricing freshness"],
            "edi_docs_needed": ["edi documents", "edi 850", "edi 810", "edi 855"],
            "approval_routing_help": ["approval", "approver", "routing"],
            "roles_permissions_troubleshooting": ["role", "permission", "pay now"],
            "asn_definition": ["asn", "advanced shipment notification"],
            "order_status": ["where is my order", "order status", "po"],
            "order_change_vs_return": ["change order", "return authorization", "shipped"],
            "invoice_payment_flow": ["pay invoice", "payment", "guest"],
            "renewals_hub_overview": ["renewals hub", "renewal"],
            "shipping_constraints": ["shipping", "cutoff", "saturday delivery", "will call"]
        }
        for intent_id, keywords in keyword_map.items():
            if any(keyword in prompt_lower for keyword in keywords):
                return intent_id
        return "integration_path_select"

    def _extract_slots(self, prompt):
        slots = {}
        order_match = re.search(r"\bPO\s*(\d+)\b", prompt, re.IGNORECASE)
        if order_match:
            slots["order_id"] = order_match.group(1)
        invoice_match = re.search(r"\binvoice\s*(\d+)\b", prompt, re.IGNORECASE)
        if invoice_match:
            slots["invoice_id"] = invoice_match.group(1)
        tracking_match = re.search(r"\btracking\s*(\w+)\b", prompt, re.IGNORECASE)
        if tracking_match:
            slots["tracking_number"] = tracking_match.group(1)
        return slots

    def _select_intent(self, intent_id):
        for intent in self.intents:
            if intent.get("intent_id") == intent_id:
                return intent
        return None

    def handle(self, prompt):
        intent_id = self._classify_intent(prompt)
        intent = self._select_intent(intent_id)
        slots = self._extract_slots(prompt)
        retrieval_result = self.retrieval.retrieve(intent_id, prompt)
        citations = retrieval_result["citations"]
        context = pack_context(retrieval_result["objects"])

        if self.policy["gates"]["citation_gate"]["required_for_factual_answers"] and not citations:
            return {
                "intent_id": intent_id,
                "response": self.policy["gates"]["citation_gate"]["fail_closed_response"],
                "citations": [],
                "tool_call": None
            }

        tool_call = None
        if intent and intent.get("tool_actions"):
            tool_spec = intent["tool_actions"][0]
            tool_name = tool_spec["tool"]
            required_slots = self.policy["tool_requirements"][tool_name]["required_slots"]
            if all(slot in slots for slot in required_slots):
                tool_call = {
                    "tool": tool_name,
                    "args": {slot: slots[slot] for slot in required_slots}
                }
            else:
                return {
                    "intent_id": intent_id,
                    "response": "I need additional details before I can check that. Please provide the required identifier.",
                    "citations": citations,
                    "tool_call": None
                }

        tool_result = None
        if tool_call:
            tool_result = self.tools.call(tool_call["tool"], tool_call["args"], intent_id)

        citation_pack = pack_citations(citations)
        response_parts = []
        if context:
            response_parts.append(" ".join(context))
        if tool_result:
            response_parts.append(f"Tool result: {tool_result}")
        if not response_parts:
            response_parts.append("I can help with that. Please provide more detail if needed.")

        return {
            "intent_id": intent_id,
            "response": " ".join(response_parts),
            "citations": citation_pack,
            "tool_call": tool_call,
            "tool_result": tool_result
        }
