"""Entry point for llm-as-judge-evaluator.

Run: ``python -m src.main``
"""
from __future__ import annotations

from src.agent import JudgeAgent
from src.mock_llm import MockLLM


def main() -> None:
    llm = MockLLM(seed=43)
    agent = JudgeAgent(llm=llm)
    print(agent.run('What is 2+2 | 4'))


if __name__ == "__main__":
    main()
