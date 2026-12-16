from smolagents import CodeAgent, LiteLLMModel
from str_tools import get_fake_weather, fake_multiply

# connect to local Ollama using LiteLLMModel
model = LiteLLMModel(
    model_id="ollama_chat/qwen2.5:1.5b",
    api_base="http://localhost:11434",
    api_key="ollama",  # dummy value
    num_ctx=8192,  # important: Ollama's context window is small - 2048
)

# create an agent that can use the dummy tools
agent = CodeAgent(
    tools=[get_fake_weather, fake_multiply],
    model=model,
    add_base_tools=False,  # only use the custom ones
)
