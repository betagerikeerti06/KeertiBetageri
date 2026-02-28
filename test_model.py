from gpt4all import GPT4All

print("Loading model... This will download ~2GB on first run.")
print("Please wait...\n")

# This will automatically download the model
model = GPT4All("orca-mini-3b-gguf2-q4_0.gguf")
print("✓ Model loaded successfully!\n")

# Test it with a simple question
print("Testing the model...")
response = model.generate("What is Python programming language?", max_tokens=200)
print(f"AI: {response}\n")

# Interactive chat
print("You can now chat! Type 'quit' to exit.\n")
while True:
    user_input = input("You: ")
    if user_input.lower() in ['quit', 'exit', 'q']:
        print("Goodbye!")
        break
    
    response = model.generate(user_input, max_tokens=200)
    print(f"AI: {response}\n")