import unittest
from unittest.mock import patch
import omni_runtime


class ProviderRoutingTests(unittest.TestCase):
    @patch.dict("os.environ", {"OMNI_PROVIDER":"ollama","OMNI_MODEL":"local-test","OMNI_BASE_URL":"http://127.0.0.1:11434/v1"}, clear=True)
    @patch("omni_runtime._openai_compatible", return_value="local response")
    def test_default_local_provider_needs_no_key(self, call):
        self.assertEqual(omni_runtime.complete("hello"),"local response")
        self.assertEqual(call.call_args.args[1:4],("local-test","http://127.0.0.1:11434/v1",None))

    @patch.dict("os.environ", {"OMNI_PROVIDER":"ollama","OMNI_API_KEY":"local-token","OMNI_MODEL":"local-test"}, clear=True)
    @patch("omni_runtime._openai_compatible", return_value="local response")
    def test_local_compatible_endpoint_accepts_optional_key(self, call):
        self.assertEqual(omni_runtime.complete("hello"),"local response")
        self.assertEqual(call.call_args.args[3],"local-token")

    @patch.dict("os.environ", {"OMNI_PROVIDER":"anthropic","ANTHROPIC_API_KEY":"test-key","OMNI_MODEL":"test-model"}, clear=True)
    @patch("omni_runtime._anthropic", return_value="anthropic response")
    def test_anthropic_adapter(self, call):
        self.assertEqual(omni_runtime.complete("hello"),"anthropic response")
        self.assertEqual(call.call_args.args[1],"test-model")

    @patch.dict("os.environ", {"OMNI_PROVIDER":"gemini","GEMINI_API_KEY":"test-key","OMNI_MODEL":"test-model"}, clear=True)
    @patch("omni_runtime._gemini", return_value="gemini response")
    def test_gemini_adapter(self, call):
        self.assertEqual(omni_runtime.complete("hello"),"gemini response")

    @patch.dict("os.environ", {"OMNI_PROVIDER":"openai-compatible"}, clear=True)
    def test_remote_requires_key(self):
        with self.assertRaises(omni_runtime.ProviderError):
            omni_runtime.complete("hello")

    @patch.dict("os.environ", {"OMNI_PROVIDER":"invalid"}, clear=True)
    def test_unknown_provider_is_explicit(self):
        with self.assertRaises(omni_runtime.ProviderError):
            omni_runtime.complete("hello")


if __name__=="__main__":
    unittest.main()
