"""The model id reaches ChatGroq. langchain_groq and dotenv are stubbed, so no network or key is needed."""
import importlib
import os
import sys
import unittest
from unittest.mock import MagicMock, patch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def load_helper(env):
    chat = MagicMock()
    stubs = {"dotenv": MagicMock(), "langchain_groq": MagicMock(ChatGroq=chat)}
    with patch.dict(sys.modules, stubs), patch.dict(os.environ, env, clear=True):
        sys.modules.pop("llm_helper", None)
        importlib.import_module("llm_helper")
        sys.modules.pop("llm_helper", None)
    return chat


class ModelSelectionTests(unittest.TestCase):
    def test_default_is_a_current_groq_model(self):
        chat = load_helper({"GROQ_API_KEY": "test-key"})
        self.assertEqual(chat.call_args.kwargs["model_name"], "openai/gpt-oss-120b")

    def test_env_var_overrides_the_model(self):
        chat = load_helper({"GROQ_API_KEY": "test-key", "GROQ_MODEL": "some/other-model"})
        self.assertEqual(chat.call_args.kwargs["model_name"], "some/other-model")

    def test_missing_key_still_fails_loudly(self):
        with self.assertRaisesRegex(ValueError, "GROQ_API_KEY"):
            load_helper({})


if __name__ == "__main__":
    unittest.main()
