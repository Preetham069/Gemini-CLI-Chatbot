•	Gemini CLI Chatbot: Asynchronous Cloud API Terminal Environment
	An optimized, lightweight command-line interface (CLI) chatbot system utilizing the cloud-native Google GenAI SDK to enable real-time asynchronous streaming text interactions directly inside a native Windows terminal.

•	🧠 Architectural Overview
	This system isolates backend execution from frontend rendering layers by deploying a decoupled loop configuration. It manages API connection states continuously during an active session to preserve conversational history without additional resource overhead. 
    The execution workflow uses an operating system execution macro mapping to bypass deep directory navigation, presenting a clean, custom tool abstraction for developers.

•	🚀 Key Implementations
o	Zero-Leak Token Security: Implements environmental encapsulation using `python-dotenv`  to safeguard private cryptographic API keys, strictly keeping them out of source control.
o	Token Stream Optimization: Uses generator-based asynchronous chunk parsing to flush text data buffers directly to standard output (`stdout`) as they resolve.
o	Graceful Hardware Intercepts: Catches OS-level signal interruptions (e.g., `Ctrl+C` / `KeyboardInterrupt`) to exit cleanly without raising unsightly terminal trace dumps.
o	Custom Argument Parsing: Employs a native batch wrapper to evaluate CLI arguments, ensuring target parameters execute reliably.

•	🛠️ Tech Stack & Dependencies
o	Language: Python
o	API Engine: Google GenAI SDK (`gemini-2.5-flash`)
o	Environment Management: Python-Dotenv, Batch Scripting (Windows CLI Integration)

•	🔧 Installation & Setup

o	Clone the Repository:
   		```bash
 		  git clone [https://github.com/Preetham069/Gemini-CLI-Chatbot.git](https://github.com/Preetham069/Gemini-CLI-Chatbot.git)
   cd Gemini-CLI-Chatbot
o	Configure Environment Safeguards: Create a .env file in the root directory to store your credentials:
Code snippet
GEMINI_API_KEY=your_secured_google_api_token
o	Install Core Dependencies:
Bash
pip install google-genai python-dotenv
2.	Global System Execution Mapping: To launch the chatbot smoothly from any folder path on your machine:
o	Add the absolute directory path of this project folder to your Windows System Path environment variables.
o	Re-open your terminal and execute the custom command macro:
3.	DOS
o	ai chat
•	CLI Operations
o	ai chat : Boots the local script, initializes the GenAI client, and opens the conversational loop.
o	clear : Wipes the terminal buffer clean while retaining active session history layers.
o	exit : Terminates the cloud connection stream and safely exits to the OS workspace.

