from autogen_ext.models.google import GeminiChatCompletionClient

client = GeminiChatCompletionClient(model="gemini-2.5-flash")

response = client.create(
    messages=[{"role": "user", "content": "Summarize this: AI is transforming research workflows."}]
)

print(response.output_text)
