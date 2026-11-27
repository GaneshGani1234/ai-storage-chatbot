from openai import OpenAI

client = OpenAI(
    base_url="http://127.0.0.1:1234/v1",
    api_key="lm-studio"
)

def get_llm_response(prompt: str):
    response = client.chat.completions.create(
        model="phi-3-mini-4k-instruct",   # change to exact LM Studio model name if needed
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )
    return response.choices[0].message.content