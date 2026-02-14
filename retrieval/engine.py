import json
import os


class RetrievalEngine:
    def __init__(self, kb_objects_path):
        self.kb_objects_path = kb_objects_path
        self.objects = self._load_objects()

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
                "policy_implementation_timeline"
            ],
            "punchout_end_to_end": ["workflow_punchout_roundtrip"],
            "edi_docs_needed": ["integration_edi_docs"],
            "approval_routing_help": ["workflow_approval_routing", "feature_custom_data_capture"],
            "roles_permissions_troubleshooting": ["workflow_approval_routing"],
            "invoice_payment_flow": ["workflow_invoice_payment"],
            "renewals_hub_overview": ["feature_renewals_hub"],
            "shipping_constraints": [],
            "hosted_catalog_limits": [],
            "asn_definition": [],
            "order_status": [],
            "order_change_vs_return": []
        }
        ids = intent_map.get(intent_id, [])
        return [obj for obj in self.objects if obj.get("id") in ids]

    def retrieve(self, intent_id, prompt):
        matched = self._match_by_intent(intent_id)
        if not matched:
            prompt_lower = prompt.lower()
            matched = [
                obj
                for obj in self.objects
                if prompt_lower in (obj.get("title", "").lower() + " " + obj.get("summary", "").lower())
            ]
        citations = []
        for obj in matched:
            source = obj.get("source", {})
            ref = source.get("source_ref")
            if ref:
                citations.append(ref)
        return {"objects": matched, "citations": citations}
