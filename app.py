import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load environment variables from the hidden .env file
load_dotenv()

def initialize_client() -> genai.Client:
    """Initializes and returns the GenAI client using the environment key."""
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("[ERROR] Gemini API key not found. Please check your .env file.")
        sys.exit(1)
    
    return genai.Client(api_key=api_key)

def start_chatbot():
    client = initialize_client()
    
    # Using the standard production-grade model
    model_id = "gemini-2.5-flash"
    
    # Define professional system parameters
    config = types.GenerateContentConfig(
        system_instruction=(
            "You are a highly capable engineering assistant. "
            "Provide clear, structured, and technically accurate responses optimized for a terminal interface."
        ),
        temperature=0.7
    )
    
    # Initialize a continuous conversation session
    chat = client.chats.create(model=model_id, config=config)
    
    # Clear screen for a clean terminal environment
    os.system('cls' if os.name == 'nt' else 'clear')
    
    print("====================================================")
    print("               LOCAL_AI_CHATBOT STARTED             ")
    print("            [Engine: Google Gemini API]             ")
    print("====================================================")
    print("Type your message and press Enter.")
    print("Type 'exit', 'quit', or 'clear' to manage the session.\n")

    while True:
        try:
            # Blue text formatting for user prompt
            user_input = input("\033[1;34mYou > \033[0m").strip()
            
            if not user_input:
                continue
                
            if user_input.lower() in ['exit', 'quit']:
                print("\nTerminating active session. Goodbye!")
                break
                
            if user_input.lower() == 'clear':
                os.system('cls' if os.name == 'nt' else 'clear')
                print("Conversation screen cleared. Context preserved.\n")
                continue

            # Green text formatting for AI response
            print("\033[1;32mAI > \033[0m", end="", flush=True)
            
            # Request token streaming from the cloud engine
            response_stream = chat.send_message_stream(user_input)
            for chunk in response_stream:
                print(chunk.text, end="", flush=True)
            print("\n")

        except KeyboardInterrupt:
            print("\n\nSession interrupted via hardware macro. Exiting.")
            break
        except Exception as e:
            print(f"\n[Execution Error]: {e}\n")

if __name__ == "__main__":
    start_chatbot()