import re
import sys

def get_chatbot_response(user_input):
    # Convert input to lowercase to ensure case-insensitivity
    user_input = user_input.lower()

    # Rule 1: Greetings
    if re.search(r'\b(hi|hello|hey|hola)\b', user_input):
        return "Hello! I am your friendly neighborhood assistant. How can I help you today?"

    # Rule 2: Identity / Name
    elif re.search(r'\b(your name|who are you|what are you)\b', user_input):
        return "I am a simple rule-based chatbot built in Python!"

    # Rule 3: Well-being check
    elif re.search(r'\b(how are you|how\'s it going|how do you do)\b', user_input):
        return "I'm doing great, thank you for asking! Just processing some text. How are you?"

    # Rule 4: Asking for help/capabilities
    elif re.search(r'\b(help|do for me|functions|features)\b', user_input):
        return "I can answer basic greetings, tell you who I am, check up on you, or help you exit this chat!"

    # Rule 5: Expressions of gratitude
    elif re.search(r'\b(thank you|thanks|appreciate)\b', user_input):
        return "You're very welcome! Let me know if you need anything else."

    # Rule 6: Exit/Goodbye commands (handled inside the main loop too, but nice to have a response)
    elif re.search(r'\b(bye|goodbye|exit|quit)\b', user_input):
        return "Goodbye! Have a fantastic day ahead!"

    # Fallback/Default Rule: When no predefined rules match
    else:
        return "I'm sorry, I didn't quite catch that. Could you try rephrasing? (Type 'help' to see what I can do)"


def start_chat():
    print("==================================================")
    print("      RULE-BASED CHATBOT INITIALIZED             ")
    print("      (Type 'bye', 'exit', or 'quit' to stop)     ")
    print("==================================================")
    
    while True:
        try:
            # Capture user input
            user_input = input("\nYou: ")
            
            # Clean up extra spaces
            user_input = user_input.strip()
            
            # Skip empty inputs
            if not user_input:
                continue
                
            # Check for termination keywords immediately
            if re.search(r'\b(bye|exit|quit)\b', user_input.lower()):
                print(f"Chatbot: {get_chatbot_response(user_input)}")
                break
                
            # Get response from our rule engine
            response = get_chatbot_response(user_input)
            print(f"Chatbot: {response}")
            
        except (KeyboardInterrupt, EOFError):
            print("\nChatbot: Program interrupted. Goodbye!")
            sys.exit()

# Run the chatbot application
if __name__ == "__main__":
    start_chat()