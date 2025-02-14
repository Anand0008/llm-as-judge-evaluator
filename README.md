# LLM-as-Judge Evaluator

> Use an LLM to score candidate answers on a 1-10 scale.

Implements the judge-model pattern: given a question and a candidate answer (pipe-delimited input), the judge LLM scores the answer from 1 to 10. Useful for automated evaluation of RAG pipelines and agent outputs.

This is a **learning exercise / pattern demo, not a production system.** The default
`MockLLM` returns deterministic canned responses so the agent loop is fully runnable
without any API keys.

## Quickstart

```bash
pip install -r requirements.txt
python -m src.main
```

## Sample Output

```
7
```

## Architecture

Parse pipe-delimited input, build scoring prompt, return raw LLM score.


```
input (q|a) -> parse -> score prompt -> LLM -> score string
```


## Notes

- Uses a deterministic `MockLLM` by default. To swap in a real provider:
  ```python
  from src.mock_llm import MockLLM
  llm = MockLLM.with_real_llm(provider="openai")  # requires OPENAI_API_KEY env var
  ```
- License: MIT.
- Inspired by patterns from the agentic-AI ecosystem; original implementation.
