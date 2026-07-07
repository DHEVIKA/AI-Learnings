# from groq import Groq
# from dotenv import load_dotenv
# import os

# # Load environment variables from .env
# load_dotenv()

# # Create Groq client
# client = Groq(
#     api_key=os.getenv("GROQ_API_KEY")
# )

# print("=" * 50)
# print(" Welcome to Groq LLM Chat")
# print(" Type 'exit' to quit")
# print("=" * 50)

# while True:

#     question = input("\nYou : ")

#     if question.lower() == "exit":
#         print("\nThank you!")
#         break

#     response = client.chat.completions.create(
#         model="llama-3.3-70b-versatile",
#         messages=[
#             {
#                 "role": "system",
#                 "content": "You are a helpful AI assistant."
#             },
#             {
#                 "role": "user",
#                 "content": question
#             }
#         ],
#         temperature=0.7,
#         max_tokens=1024
#     )

#     answer = response.choices[0].message.content

#     print("\nAI :", answer)



import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

# Read API key
my_api_key = os.getenv("GROQ_API_KEY")

# Check if API key exists
if not my_api_key:
    raise ValueError("API key not found!")

# Create Groq client
client = Groq(api_key=my_api_key)

# Model name
model = "llama-3.3-70b-versatile"

# User prompt
role = "user"
prompt = "Do you know AI?"

# Create message dictionary
message = {
    "role": role,
    "content": prompt
}

# Messages list
messages = [message]

# Call the model
response = client.chat.completions.create(
    model=model,
    messages=messages
)

# Print complete response object
print(response)

print("-" * 50)

# Print only the generated answer
answer = response.choices[0].message.content
print(answer)