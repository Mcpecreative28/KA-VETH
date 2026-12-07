import io
import os
import unittest
from unittest.mock import patch

import omni_terminal


class TermuxExperienceTests(unittest.TestCase):
    def test_doctor_does_not_expose_provider_secret(self):
        with patch.dict(os.environ, {
            "OMNI_PROVIDER": "openai-compatible",
            "OMNI_API_KEY": "never-print-this-secret",
            "OMNI_MODEL": "test-model",
        }, clear=True):
            report = omni_terminal.doctor_report()
        rendered = repr(report)
        self.assertNotIn("never-print-this-secret", rendered)
        key_row = next(row for row in report if row[0] == "Provider key")
        self.assertEqual(key_row[2], "Configured · hidden")

    def test_banner_has_product_identity(self):
        output = io.StringIO()
        omni_terminal.render_banner(output)
        self.assertIn("KAVETH", output.getvalue())
        self.assertIn("BUILD WITH INTENT", output.getvalue())

    def test_doctor_reports_python_requirement(self):
        report = omni_terminal.doctor_report()
        self.assertIn("Python", [row[0] for row in report])
        self.assertIn("AI provider", [row[0] for row in report])


if __name__ == "__main__":
    unittest.main()
