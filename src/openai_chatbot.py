import os
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()
key=os.getenv("API_KEY")
# Step 1: Apni API Key ko code me securely use karna
# Apni API key ko direct code me mat daalo. Iski jagah,
# yahan 'YOUR_API_KEY' ki jagah apni key paste karo.
# api_key=os.getenv("API_KEY"),
# print(api_key)
client = OpenAI(
    api_key=key,
)

# Step 2: Ek loop chalao taaki tum continuously baat kar sako
print("Chatbot se baat karne ke liye 'quit' likhein.")
while True:
    user_input = input("You: ")
    if user_input.lower() == 'quit':
        break

    # Step 3: OpenAI API ko request bhejna
    try:
        completion = client.chat.completions.create(
            model="gpt-3.5-turbo", # Ya koi aur model jo tum use karna chahte ho
            messages=[
                {"role": "user", "content": user_input}
            ]
        )

        # Step 4: API se aaya hua reply print karna
        response = completion.choices[0].message.content
        print(f"Chatbot: {response}")

    except Exception as e:
        print(f"Error: {e}")

print("Chatbot se baat karna band hua.")