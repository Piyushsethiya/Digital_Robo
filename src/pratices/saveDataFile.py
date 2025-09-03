# This script facilitates a conversation between two people and saves it to a text file.

print("Start your Conversation: ")
while True:
    data1 = input("Person 1: ")
    data2 = input("Person 2: ")
    if(data1.lower() == 'exit' or data2.lower() == 'exit'):
        break
    with open("src/assets/conversation.txt",'a') as file:
        file.write(f"Person 1: {data1}\n")   
        file.write(f"Person 2: {data2}\n")   
print("file 'conversation.txt' created successfully.")
