# NLP Mini App - Chatbot


def chatbot_response(user_input):
    user_input = user_input.lower()
    if "hello" in user_input:
        return "Hi there! How can I help you today?"
    elif "movie" in user_input:
        return "I love movies! What's your favorite genre?"
    elif "bye" in user_input:
        return "Goodbye! Have a great day!"
    else:
        return "I'm not sure how to respond to that."

# Test chatbot
print(chatbot_response("Hello"))
print(chatbot_response("Tell me about a movie"))
print(chatbot_response("Bye"))
