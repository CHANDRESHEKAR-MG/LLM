import ollama
messages=[{
    "role": "system",
    "content":"you are a friendly assistant answer in simple sentences."}]
while True:
    user_prompt=input("you:")
    user_role={"role": "user", "content": user_prompt}
    messages.append(user_role)
    
    response=ollama.chat(model="llama3.2:latest", messages=messages)
    print("assistant:", response.message.content)
    
    assistant_role={"role": "assistant", "content": response.message.content}
    messages.append(assistant_role)
