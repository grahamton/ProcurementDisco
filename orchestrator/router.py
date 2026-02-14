import json
import os
import re
from orchestrator.logger import get_logger
from retrieval.engine import RetrievalEngine
from retrieval.packer import pack_citations, pack_context
from tools.router import ToolRouter

_log = get_logger("orchestrator.router")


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
        tracking_match = re.search(
            r"\btracking\s*(?:number|no|num|id|#)?\s*([A-Za-z0-9\-]+)\b",
            prompt, re.IGNORECASE
        )
        if tracking_match:
            slots["tracking_number"] = tracking_match.group(1)
        carrier_match = re.search(
            r"\b(ups|fedex|usps|dhl|ontrac|amazon)\b",
            prompt, re.IGNORECASE
        )
        if carrier_match:
            slots["carrier"] = carrier_match.group(1).upper()
        return slots

    def _select_intent(self, intent_id):
        for intent in self.intents:
            if intent.get("intent_id") == intent_id:
                return intent
        return None

    def _apply_consistency_gate(self, intent_id, slots):
        """Deterministic modality selection for the same inputs."""
        modality_rules = {
            "integration_path_select": "portal",
            "punchout_end_to_end": "punchout",
            "hosted_catalog_limits": "hosted_catalog",
            "edi_docs_needed": "edi",
            "approval_routing_help": "portal",
            "roles_permissions_troubleshooting": "portal",
            "asn_definition": "edi",
            "order_status": "portal",
            "order_change_vs_return": "portal",
            "invoice_payment_flow": "portal",
            "renewals_hub_overview": "portal",
            "shipping_constraints": "portal",
        }
        modality = modality_rules.get(intent_id, "portal")
        if intent_id == "integration_path_select":
            client_system = slots.get("client_system", "").lower()
            if "servicenow" in client_system:
                modality = "servicenow"
            elif slots.get("automation_scope") in ("po+invoice", "full_edi"):
                modality = "edi"
            elif slots.get("catalog_mode") == "dynamic":
                modality = "punchout"
        return modality

    def handle(self, prompt):
        intent_id = self._classify_intent(prompt)
        intent = self._select_intent(intent_id)
        slots = self._extract_slots(prompt)
        modality = self._apply_consistency_gate(intent_id, slots)
        _log.info("intent=%s slots=%s modality=%s", intent_id, slots, modality)
        retrieval_result = self.retrieval.retrieve(intent_id, prompt)
        citations = retrieval_result["citations"]
        context = pack_context(retrieval_result["objects"])
        _log.info("retrieval objects=%d citations=%d", len(retrieval_result["objects"]), len(citations))

        if self.policy["gates"]["citation_gate"]["required_for_factual_answers"] and not citations:
            _log.warning("citation_gate: fail_closed intent=%s", intent_id)
            return {
                "intent_id": intent_id,
                "modality": modality,
                "response": self.policy["gates"]["citation_gate"]["fail_closed_response"],
                "citations": [],
                "tool_call": None
            }

        _READ_ONLY_TOOLS = frozenset(["get_order_status", "get_invoice_status", "get_tracking"])

        tool_call = None
        if intent and intent.get("tool_actions"):
            tool_spec = intent["tool_actions"][0]
            tool_name = tool_spec["tool"]
            if not self.policy["gates"]["tool_gate"]["allow_state_changing_tools"]:
                if tool_name not in _READ_ONLY_TOOLS:
                    return {
                        "intent_id": intent_id,
                        "modality": modality,
                        "response": "That action requires a state-changing tool, which is not permitted in this scope.",
                        "citations": citations,
                        "tool_call": None
                    }
            required_slots = self.policy["tool_requirements"][tool_name]["required_slots"]
            if all(slot in slots for slot in required_slots):
                tool_call = {
                    "tool": tool_name,
                    "args": {slot: slots[slot] for slot in required_slots}
                }
            else:
                return {
                    "intent_id": intent_id,
                    "modality": modality,
                    "response": "I need additional details before I can check that. Please provide the required identifier.",
                    "citations": citations,
                    "tool_call": None
                }

        tool_result = None
        if tool_call:
            _log.info("tool_call=%s", tool_call)
            try:
                tool_result = self.tools.call(tool_call["tool"], tool_call["args"], intent_id)
            except ValueError as exc:
                _log.error("tool_error=%s", exc)
                tool_call = None
                tool_result = {"error": "Unsupported tool requested."}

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
            "modality": modality,
            "response": " ".join(response_parts),
            "citations": citation_pack,
            "tool_call": tool_call,
            "tool_result": tool_result
        }
