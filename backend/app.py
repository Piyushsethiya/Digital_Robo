from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import difflib

app = FastAPI()

# Allow React frontend to access API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, use your domain here
    allow_methods=["*"],
    allow_headers=["*"]
)

FILE_PATH = 'human_chat.txt'

class ChatInput(BaseModel):
    message: str

def load_conversation():
    try:
        with open(FILE_PATH, 'r', encoding='utf-8') as file:
            return file.readlines()
    except:
        return []

def get_bot_response(user_input, conversation):
    print(len(conversation))
    best_match = None
    highest_ratio = 0

    for i in range(0, len(conversation) - 1, 2):
        try:
            if ':' not in conversation[i]:
                continue

            p_user_input = conversation[i].strip().split(':')[1].strip()
            p_bot_response = conversation[i + 1].strip()

            ratio = difflib.SequenceMatcher(None, user_input.lower(), p_user_input.lower()).ratio()

            if ratio > highest_ratio:
                highest_ratio = ratio
                best_match = p_bot_response.split(':', 1)[1].strip()
        except:
            continue

    if highest_ratio > 0.6:
        # print(best_match)
        return best_match
    else:
        return "Sorry, I don't have an answer for that yet."

@app.post("/chat")
async def chat_endpoint(chat: ChatInput):
    conversation = load_conversation()
    # print(conversation)
    bot_response = get_bot_response(chat.message, conversation)
    return {"response": bot_response}
