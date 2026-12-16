from app import agent

message = "Use the tools to find the fake weather in Paris and compute 12.5 * 4.Then summarize both results."

result = agent.run(message)
print(result)
