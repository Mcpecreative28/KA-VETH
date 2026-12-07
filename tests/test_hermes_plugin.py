import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "integrations" / "hermes" / "omni-interop" / "__init__.py"
SPEC = importlib.util.spec_from_file_location("omni_hermes_plugin", PLUGIN)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class FakeContext:
    def __init__(self):
        self.tools = []
        self.commands = []

    def register_tool(self, **kwargs):
        self.tools.append(kwargs)

    def register_command(self, *args, **kwargs):
        self.commands.append((args, kwargs))


class HermesPluginTests(unittest.TestCase):
    def test_registers_tool_and_slash_command(self):
        ctx = FakeContext()
        MODULE.register(ctx)
        self.assertEqual(len(ctx.tools), 1)
        self.assertEqual(ctx.tools[0]["name"], "omni_command")
        self.assertEqual(len(ctx.commands), 1)
        self.assertEqual(ctx.commands[0][0][0], "omni")

    def test_tool_returns_bounded_plan(self):
        result = json.loads(MODULE.handle_tool({"intent": "review", "task": "inspect diff"}))
        self.assertEqual(result["status"], "planned")
        self.assertEqual(result["mode"], "read-only")
        self.assertIn("verification", result)

    def test_unknown_intent_does_not_execute(self):
        result = json.loads(MODULE.handle_tool({"intent": "delete-all"}))
        self.assertEqual(result["status"], "unknown_intent")
        self.assertIn("supported_intents", result)

    def test_oversized_task_is_rejected(self):
        result = json.loads(MODULE.handle_tool({"intent": "plan", "task": "x" * 8001}))
        self.assertEqual(result["status"], "rejected")

    def test_slash_command_usage(self):
        self.assertIn("/omni <", MODULE.handle_slash("help"))
        result = json.loads(MODULE.handle_slash("reverse analyze owned binary"))
        self.assertEqual(result["intent"], "reverse")
        self.assertEqual(result["status"], "planned")


if __name__ == "__main__":
    unittest.main()
