def chatbot():
    print(f"🤖 Hello! I'm your friendly chatbot. How can I assist you today?")
    print("Type 'exit' to end the chat.")
    conversation = []
    try: 
        with open('src/assets/human_chat.txt', 'r', encoding='utf-8') as file:
            conversation = file.readlines()
    except FileNotFoundError:
        print("No previous conversation found.")
    while True: 
        user_input = input("You: ")
        response = "🤖: Sorry, I don't have an answer for that yet."
        if(user_input.lower() == 'exit'):
            print("🤖: Goodbye! Have a great day!")
            break
        for i in range(0, len(conversation), 2):
            try:
                p_user_input = conversation[i].strip().split(':')[1]
                p_bot_response = conversation[i+1].strip()
                if(user_input.lower() in p_user_input.lower()):
                    response = f"🤖: {p_bot_response.split(':')[1]}"
                    break
            except:
                continue
        print(response)


# demo pratices 

    # while True:
    #     user_input = input("You: ")
    #     if user_input.lower() == 'exit':
    #         print("🤖: Goodbye! Have a great day!")
    #         break
    #     if "hello" in user_input.lower():
    #         print(f"🤖: Hello bhai! kaise he tu.. ")
    #     elif "badiya" in user_input.lower():
    #         print(f"🤖: Fir the mst kam he bhai, Or bta kuch kam he kya he!")
    #     else:
    #         print(f"🤖: Sorry, dost per isper abhi meri training baki he..,  tu chinta mat kar agli bar me teyar rahunga")
if __name__ == "__main__":
    chatbot()