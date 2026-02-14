import json
import os
import re
from orchestrator.logger import get_logger

_log = get_logger("retrieval.engine")


class RetrievalEngine:
    def __init__(self, kb_objects_path):
        self.kb_objects_path = kb_objects_path
        self.objects = self._load_objects()
        _log.info("loaded %d KB objects", len(self.objects))

    def _load_objects(self):
        objects = []
        if not os.path.isdir(self.kb_objects_path):
            return objects
        for name in os.listdir(self.kb_objects_path):
            if not name.endswith(".json"):
                continue
            path = os.path.join(self.kb_objects_path, name)
            try:
                with open(path, "r", encoding="utf-8") as handle:
                    objects.append(json.load(handle))
            except (OSError, json.JSONDecodeError):
                continue
        return objects

    def _match_by_intent(self, intent_id):
        intent_map = {
            "integration_path_select": [
                "workflow_punchout_roundtrip",
                "integration_formats",
                "feature_service_bridge",
                "policy_implementation_timeline",
                "policy_security_posture"
            ],
            "punchout_end_to_end": ["workflow_punchout_roundtrip"],
            "edi_docs_needed": ["integration_edi_docs"],
            "approval_routing_help": ["workflow_approval_routing", "feature_custom_data_capture"],
            "roles_permissions_troubleshooting": ["workflow_approval_routing"],
            "invoice_payment_flow": ["workflow_invoice_payment"],
            "renewals_hub_overview": ["feature_renewals_hub"],
            "shipping_constraints": ["workflow_punchout_roundtrip"],
            "hosted_catalog_limits": ["integration_formats"],
            "asn_definition": ["integration_edi_docs"],
            "order_status": ["workflow_punchout_roundtrip"],
            "order_change_vs_return": ["workflow_punchout_roundtrip"]
        }
        ids = intent_map.get(intent_id, [])
        return [obj for obj in self.objects if obj.get("id") in ids]

    def retrieve(self, intent_id, prompt):
        matched = self._match_by_intent(intent_id)
        used_fallback = False
        _STOP_WORDS = frozenset(
            "a an the is are was were be been being do does did "
            "have has had having will would shall should may might "
            "can could i me my we our you your he she it they them "
            "this that these those what which who whom how when where "
            "why and or but not no nor so yet for at by from in into "
            "of on to with about".split()
        )
        if not matched:
            used_fallback = True
            prompt_lower = prompt.lower()
            keywords = [w for w in re.findall(r"\w+", prompt_lower) if w not in _STOP_WORDS]
            if keywords:
                matched = [
                    obj for obj in self.objects
                    if any(
                        kw in (obj.get("title", "").lower() + " " + obj.get("summary", "").lower())
                        for kw in keywords
                    )
                ]
        _log.debug("intent=%s matched=%d fallback=%s", intent_id, len(matched), used_fallback)
        citations = []
        for obj in matched:
            source = obj.get("source", {})
            ref = source.get("source_ref")
            if ref:
                citations.append(ref)
        return {"objects": matched, "citations": citations}
