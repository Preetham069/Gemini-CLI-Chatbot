@echo off
REM Check if the first argument passed to 'ai' is exactly 'chat'
if "%1"=="chat" (
    REM Navigate to your internet-connected Gemini chatbot folder
    cd /d "V:\Gemini-CLI-Chatbot"
    
    REM Run the python script
    python app.py
) else (
    echo [Error] Unknown command. Did you mean: ai chat
)