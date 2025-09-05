import os
from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline
import torch

from dotenv import load_dotenv
load_dotenv()
Token=os.getenv("HF_TOKEN")

# Step 2: Naya conversational model aur tokenizer load karna
try:
    tokenizer = AutoTokenizer.from_pretrained("microsoft/DialoGPT-medium", token=Token)
    model = AutoModelForCausalLM.from_pretrained("microsoft/DialoGPT-medium", token=Token)
    print("Conversational model and tokenizer successfully loaded!")
except Exception as e:
    print(f"Error loading the model: {e}")
    print("Please check your token, internet connection, and make sure you have PyTorch installed.")
    exit()

# Step 3: Conversation history ke liye variable banate hain
chat_history_ids = None

# Step 4: Ek loop chalao taaki tum continuously baat kar sako
print("Chatbot se baat karne ke liye 'quit' likhein.")
while True:
    user_input = input("You: ")
    if user_input.lower() == 'quit':
        break
    
    # User input ko tokenized (encoded) karte hain
    # 'return_tensors='pt' ka matlab hai ki output ek PyTorch tensor hoga
    new_user_input_ids = tokenizer.encode(user_input + tokenizer.eos_token, return_tensors='pt')

    # Purani chat history aur naye input ko jodte hain
    bot_input_ids = torch.cat([chat_history_ids, new_user_input_ids], dim=-1) if chat_history_ids is not None else new_user_input_ids
    MAX_CHAT_HISTORY_LENGTH = 700  # Adjust this value as needed

    if bot_input_ids.shape[-1] > MAX_CHAT_HISTORY_LENGTH:
        bot_input_ids = bot_input_ids[:, -MAX_CHAT_HISTORY_LENGTH:]
    # Chatbot ko response generate karne ke liye kehte hain
    chat_history_ids = model.generate(bot_input_ids, max_length=1000, pad_token_id=tokenizer.eos_token_id, do_sample= True, top_k=50, top_p=0.95,)
    
    # Chatbot ke response ko decode (text me convert) karte hain
    response = tokenizer.decode(chat_history_ids[:, bot_input_ids.shape[-1]:][0], skip_special_tokens=True)
    print(f"Chatbot: {response}")

print("Chatbot se baat karna band hua.")