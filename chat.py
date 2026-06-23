def chatbot():
    print("Simple Chatbot")
    print("Type 'bye' to exit.")

    while True:
        user = input("You: ").lower()

        if user == "hello" or user == "hi":
            print("ThinkBot: Hello! How are you?")
        elif user ==  "What is your job":
            print("ThinkBot:My job is to Assist you sir")
        elif user == "what is your name":
            print("ThinkBot: My name is ChatBot.")
        elif user == "bye":
            print("ThinkBot:bye sir!")
            break
        else:
            print("Bot: Sorry, I don't understand.")

chatbot()


