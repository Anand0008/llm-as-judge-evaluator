"""Smoke tests for llm-as-judge-evaluator."""
from src.agent import JudgeAgent
from src.mock_llm import MockLLM


def _agent():
    return JudgeAgent(llm=MockLLM(seed=42))


def test_returns_score_string():
    agent = _agent()
    _result = agent.run("What is 2+2 | 4")
    assert isinstance(_result, str) and _result.strip() in {str(i) for i in range(1, 11)}


