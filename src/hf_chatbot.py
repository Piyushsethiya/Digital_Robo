# run command 
# uvicorn hf_chatbot:app --reload

from fastapi import FastAPI
from pydantic import BaseModel
import os
from transformers import AutoModelForCausalLM, AutoTokenizer
import torch
from dotenv import load_dotenv
from fastapi.middleware.cors import CORSMiddleware

# Load environment variables
load_dotenv()
Token = os.getenv("HF_TOKEN")

# Load model and tokenizer
try:
    tokenizer = AutoTokenizer.from_pretrained("microsoft/DialoGPT-medium", token=Token)
    model = AutoModelForCausalLM.from_pretrained("microsoft/DialoGPT-medium", token=Token)
    print("Conversational model and tokenizer successfully loaded!")
except Exception as e:
    print(f"Error loading the model: {e}")
    exit()

chat_history_ids = None

# FastAPI app
app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Message(BaseModel):
    message: str

@app.post("/chat")
def chat_endpoint(msg: Message):
    global chat_history_ids
    user_input = msg.message

    new_user_input_ids = tokenizer.encode(user_input + tokenizer.eos_token, return_tensors='pt')
    bot_input_ids = torch.cat([chat_history_ids, new_user_input_ids], dim=-1) if chat_history_ids is not None else new_user_input_ids

    MAX_CHAT_HISTORY_LENGTH = 700
    if bot_input_ids.shape[-1] > MAX_CHAT_HISTORY_LENGTH:
        bot_input_ids = bot_input_ids[:, -MAX_CHAT_HISTORY_LENGTH:]

    chat_history_ids = model.generate(
        bot_input_ids,
        max_length=1000,
        pad_token_id=tokenizer.eos_token_id,
        do_sample=True,
        top_k=50,
        top_p=0.95,
    )

    response = tokenizer.decode(chat_history_ids[:, bot_input_ids.shape[-1]:][0], skip_special_tokens=True)
    return {"response": response}
