"""Web-only helpers; the evaluated runner remains unchanged."""
import json
import threading

MAX_QUESTION_CHARS = 2_000
HISTORY_TURNS = 3
MAX_HISTORY_ANSWER_CHARS = 12_000


def conversation_history(chat):
    """Convert prior completed turns into messages for the existing runner."""
    messages = []
    for turn in chat[-HISTORY_TURNS:]:
        if turn["result"].get("infrastructure_error"):
            continue
        answer = json.dumps(turn["result"]["answer"], ensure_ascii=False)
        if len(answer) > MAX_HISTORY_ANSWER_CHARS:
            answer = json.dumps({
                "status": "context_omitted",
                "reason": "Previous answer exceeded the history size limit."
            })
        messages.extend([
            {"role": "user", "content": turn["question"]},
            {"role": "assistant", "content": answer},
        ])
    return messages


class RequestBudget:
    """Best-effort shared, in-process request limit, not a billing cap."""
    def __init__(self, limit):
        self.limit = limit
        self.used = 0
        self.lock = threading.Lock()

    def take(self):
        with self.lock:
            if self.used >= self.limit:
                return False
            self.used += 1
            return True
