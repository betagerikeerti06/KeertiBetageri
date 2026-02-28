from gpt4all import GPT4All

# Small & fast model - will auto download ~1GB on first run
model = GPT4All("Llama-3.2-1B-Instruct-Q4_0.gguf")
print("Model loaded successfully")

def analyze_contract(text):
    prompt = f"""Analyze this contract and provide:
1. Key clauses summary
2. Potential risks
3. Important dates
4. Recommendations

Contract:
{text[:2000]}

Analysis:"""

    with model.chat_session():
        response = model.generate(prompt, max_tokens=500)
    return response