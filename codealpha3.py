def simple_chatbot():
    print("Chatbot: Hi! Type 'hello','good morning','how are you?', or 'bye' to talk. Type 'exit' to quit.")
    
    while True:
        user_input = input("You: ").lower()

        if user_input == "hello":
            print("Chatbot: Hi!")
        elif user_input == "good morning":
            print("Chatbot: A Very Good Morning!")
        elif user_input == "how are you?":
            print("Chatbot: I'm fine, thanks!")
        elif user_input == "bye":
            print("Chatbot: Goodbye!")
        elif user_input == "exit":
            print("Chatbot: Chat ended.")
            break
        else:
            print("Chatbot: I don't understand that.")

# Run the chatbot
simple_chatbot()