from app import agent

result = agent.run(
    "Call get_fake_weather('Paris') and use the returned string directly as the "
    "weather description. Do not index it or treat it as a dictionary. "
    "Also compute 12.5 * 4 and summarize both results."
)
print(result)
