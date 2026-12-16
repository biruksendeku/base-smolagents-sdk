from smolagents import CodeAgent, LiteLLMModel
from tools import fake_multiply, get_fake_weather

# connect to local Ollama using LiteLLMModel
model = LiteLLMModel(
    # remove the "_chat" when using "ToolCallingAgent"
    model_id="ollama_chat/qwen2.5:1.5b",
    api_base="http://localhost:11434",
    api_key="ollama",  # dummy value
    num_ctx=8192,  # important: Ollama's context window is small - 2048
    max_tokens=2048,  # to avoid truncation - to avoid the last } from being lost
    max_steps=3,  #  spending a lot of tokens reasoning its way into shortcuts - so it must finish sooner
    planning_interval=2,  # so the model plans once and executes, rather than re-planning every step and drifting
)

# create an agent that can use the dummy tools
agent = CodeAgent(
    tools=[get_fake_weather, fake_multiply],
    model=model,
    add_base_tools=False,  # only use the custom ones
)
