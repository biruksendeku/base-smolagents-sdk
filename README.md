# Base Smolagents SDK

This project uses [Smolagents](https://github.com/huggingface/smolagents) with
`LiteLLMModel` to connect a local [Ollama](https://ollama.com/) model to two
custom dummy tools:

- `get_fake_weather(city)`: returns a dummy weather description for a city.
- `fake_multiply(a, b)`: returns the product of two numbers.

## Run the example

1. Install the Python dependencies.

   ```powershell
   pip install smolagents
   ```

2. Start Ollama locally.

   ```powershell
   ollama serve
   ```

3. Pull the model used by the example.

   ```powershell
   ollama pull qwen2.5:1.5b
   ```

4. Run the agent.

   ```powershell
   python run_agent.py
   ```

## Ollama model configuration

The model in `app.py` is configured with:

- `model_id="ollama_chat/qwen2.5:1.5b"` to connect to the local Ollama model.
- `api_base="http://localhost:11434"` to use the default Ollama API address.
- `api_key="ollama"` as a dummy value required by the model configuration.
- `num_ctx=8192` to set the context window explicitly. Ollama's context window
  is small, including in the original `2048`-token configuration.
- `max_tokens=2048` to avoid output truncation and prevent the final `}` from
  being lost.
- `max_steps=3` to limit reasoning shortcuts because the model spends many
  tokens reasoning its way toward shorter solutions.
- `planning_interval=2` so the model plans once and executes instead of
  re-planning every step and drifting.

## Code notes

The comments in the original source files provide these important notes:

- Remove `_chat` from `model_id` when using `ToolCallingAgent`:
  `ollama/qwen2.5:1.5b`.
- `LiteLLMModel` uses the Ollama chat endpoint in this `CodeAgent` example.
- `num_ctx=8192` is important for this model because its context window is
  small (`2048` in the original note).
- `max_tokens=2048` helps avoid truncation and avoid losing the last `}`.
- `max_steps=3` helps the model finish sooner instead of spending a lot of
  tokens on shortcuts.
- `planning_interval=2` reduces repeated planning so the model can plan once
  and execute.
- `add_base_tools=False` limits the agent to custom tools only.
- `agent.run(...)` is defined in `run_agent.py`; the current prompt asks the
  agent to use the tools to find Paris weather and compute `12.5 * 4`, then
  summarize both results.

The original commented-out alternative prompt in `run_agent.py` is:

```text
Call get_fake_weather('Paris') and use the returned string directly as the
weather description. Do not index it or treat it as a dictionary.
Also compute 12.5 * 4 and summarize both results.
```

## Weather example

`get_fake_weather` currently recognizes these sample cities:

| City | Returned weather |
| --- | --- |
| Paris | `18°C, sunny` |
| Lomdon | `12°C, rainy` |
| Any other city | `20°C, cloudy` |

The implementation in `tools.py` contains the typo `"lomdon"` intentionally,
matching the original source. The tool normalizes the input city name with
`title()` before looking it up.
