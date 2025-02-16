"""JudgeAgent — Scores a (question, answer) pair on a 1-10 scale using the LLM."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class JudgeAgent:
    llm: object  # MockLLM or real-LLM wrapper

    def run(self, user_input: str) -> str:
        # user_input is a pipe-delimited (question, candidate_answer)
        parts = user_input.split('|', 1)
        q, ans = parts[0].strip(), (parts[1].strip() if len(parts) > 1 else '')
        raw = self.llm.respond(f'Score 1-10 the answer to {q}: {ans}')
        return raw
