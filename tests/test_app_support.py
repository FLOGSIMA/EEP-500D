"""Offline tests for the web wrapper (no API requests or database files)."""
import concurrent.futures
import json
import unittest

from app_support import RequestBudget, conversation_history, MAX_HISTORY_ANSWER_CHARS


def turn(question, answer, error=False):
    return {"question": question, "result": {"answer": answer, "infrastructure_error": error}}


class WebSupportTests(unittest.TestCase):
    def test_history_preserves_last_three_turns(self):
        chat = [turn(f"Q{i}", {"rows": [[i]]}) for i in range(5)]
        history = conversation_history(chat)
        self.assertEqual([m["role"] for m in history], ["user", "assistant"] * 3)
        self.assertEqual([m["content"] for m in history[::2]], ["Q2", "Q3", "Q4"])
        self.assertEqual(json.loads(history[-1]["content"])["rows"], [[4]])

    def test_infrastructure_errors_are_skipped(self):
        self.assertEqual(conversation_history([turn("Q", {"reason": "secret"}, True)]), [])

    def test_large_history_answer_is_bounded(self):
        history = conversation_history([turn("Q", {"rows": ["x" * MAX_HISTORY_ANSWER_CHARS]})])
        self.assertEqual(json.loads(history[-1]["content"])["status"], "context_omitted")

    def test_shared_budget_is_thread_safe(self):
        budget = RequestBudget(10)
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as executor:
            result = list(executor.map(lambda _: budget.take(), range(50)))
        self.assertEqual(sum(result), 10)
        self.assertFalse(budget.take())


if __name__ == "__main__":
    unittest.main()
