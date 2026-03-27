from openai import OpenAI
# import os
client = OpenAI(
    # api_key=os.environ.get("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"),
    api_key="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",
    base_url="https://api.groq.com/openai/v1",
)

response = client.responses.create(
    input="Explain the importance of fast language models",
    model="openai/gpt-oss-20b",
)

print(response.output_text)
