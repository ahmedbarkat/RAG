from llm_service import ask_ai

messages = [
    {
        "role": "system",
     "content": "You are a helpful assistant."
     },
]

print("Asking AI...")
print("Type exit to quit.")
while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        break
    messages.append({"role": "user", "content": user_input})
    response = ask_ai(messages)
    print(f"AI: {response}")