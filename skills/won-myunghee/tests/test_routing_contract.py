from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parents[1]
SCRIPT = SKILL_ROOT / "scripts" / "validate_route.py"
CONTRACT = json.loads((SKILL_ROOT / "references" / "routing-contract.json").read_text())
VALID_ROUTE = {
    **CONTRACT["safe_default"],
    "conversation_mode": "analysis",
    "request_class": "portfolio_analysis",
    "needs_ninjaassist": True,
}


def validate(payload, *, safe_default=False):
    command = [sys.executable, str(SCRIPT)]
    if safe_default:
        command.append("--safe-default")
    return subprocess.run(command, input=json.dumps(payload), capture_output=True, text=True)


class RoutingContractTests(unittest.TestCase):
    def test_substantive_finance_can_route_to_internal_ninjaassist(self):
        result = validate(VALID_ROUTE)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout), VALID_ROUTE)

    def test_removed_workflow_cannot_be_selected(self):
        for route in (
            {**VALID_ROUTE, "needs_world_memory": True},
            {**VALID_ROUTE, "request_class": "world_memory_write"},
            {**VALID_ROUTE, "write_intent": "explicit_world_memory_write"},
        ):
            with self.subTest(route=route):
                self.assertEqual(validate(route).returncode, 2)

    def test_external_memory_request_has_no_write_or_analysis_route(self):
        route = {**CONTRACT["safe_default"], "request_class": "external_memory_request"}
        result = validate(route)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse(json.loads(result.stdout)["needs_ninjaassist"])

    def test_extra_key_and_unknown_enum_are_rejected(self):
        extra = validate({**VALID_ROUTE, "reasoning": "hidden"})
        self.assertEqual(extra.returncode, 2)
        self.assertIn("extra keys", extra.stderr)
        unknown = validate({**VALID_ROUTE, "conversation_mode": "urgent_alpha"})
        self.assertEqual(unknown.returncode, 2)
        self.assertIn("conversation_mode", unknown.stderr)

    def test_safe_default_disables_analysis_and_images(self):
        result = validate({"broken": True}, safe_default=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout), CONTRACT["safe_default"])
        self.assertFalse(CONTRACT["safe_default"]["needs_ninjaassist"])
        self.assertFalse(CONTRACT["safe_default"]["needs_image"])
