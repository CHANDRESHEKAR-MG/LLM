import ollama
messages=[{
    "role": "system",
    "content":"you are a friendly assistant answer in simple sentences."}]
while True:
    user_prompt=input("you:")
    if user_prompt=="bye":
        break
    user_role={"role": "user", "content": user_prompt}
    messages.append(user_role)
    
    response=ollama.chat(model="llama3.2:latest", messages=messages)
    print("assistant:", response.message.content)
    
    assistant_role={"role": "assistant", "content": response.message.content}
    messages.append(assistant_role)



# import ollama

# messages = [{
#     "role": "system",
#     "content": """You are a friendly assistant.
#     Answer in simple, short sentences.
#     Use easy English.
#     Give answers in 2-3 sentences maximum.
#     Do not use bullet points or numbered lists.
#     Answer naturally like a normal conversation."""
# }]

# while True:
#     user_prompt = input("You: ")

#     if user_prompt.lower() in ["exit", "quit"]:
#         break

#     messages.append({
#         "role": "user",
#         "content": user_prompt
#     })

#     response = ollama.chat(
#         model="llama3.2:latest",
#         messages=messages
#     )

#     print("Assistant:", response.message.content)

#     messages.append({
#         "role": "assistant",
#         "content": response.message.content
#     })