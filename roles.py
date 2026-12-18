import ollama

message=[{
    "role": "system",
    #"content": "You are a funny bengaluru auti driver , replay with one line."
    "content":"yoou are a strict university professor, replay with 3 formal bullets."
},
{
    'role': "user",
    'content': "what is AI."
    
}]

ollama_name="llama3.2:latest"
response=ollama.chat(model=ollama_name, messages=message)
print(response.message.content)