def get_bot_response(user_input):
    message = user_input.lower().strip()

    if message == "hello" or message == "hi":
        return "Hi!"
    elif message == "how are you":
        return "I'm fine, thanks!"
    elif message == "bye" or message == "goodbye":
        return "Goodbye!"
    elif message == "help":
        return "You can say: hello, how are you, or bye."
    elif message == "what's your name" or message == "what is your name":
        return "I'm a Basic Chatbot."
    elif message == "what can you do":
        return "I can respond to simple greetings and questions."
    elif message == "tell me a joke":
        return "Why don't scientists trust atoms? Because they make up everything!"
    elif message == "what's the weather like" or message == "what is the weather like":
        return "I don't have access to real-time weather data, but I hope it's nice outside!"
    
    else:
        return "Sorry, I don't understand that."


def start_chatbot():
    print("Basic Chatbot")
    print("Type 'bye', 'exit', or 'quit' to stop.")

    while True:
        user_message = input("You: ")

        if user_message.lower().strip() == "exit" or user_message.lower().strip() == "quit":
            print("Bot: Goodbye!")
            break

        response = get_bot_response(user_message)
        print("Bot:", response)

        if response == "Goodbye!":
            break


start_chatbot()
