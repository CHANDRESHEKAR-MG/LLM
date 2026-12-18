import ollama
model_name=model="llama3.2:latest"
prompt1="Write a short story about a robot learning to dance."
#response = ollama.generate(model=model_name, prompt='What is the capital of France?',)
result=ollama.generate(model=model_name, prompt=prompt1)
#print(response['response'])
#print (response.response)
print(result['response'])