Assistant
Project Overview
This is a command-line based AI assistant built using Python.
It can chat naturally with the user and also understand file-related commands such as creating folders, finding files, and moving files on the local system.

The assistant uses an AI API to interpret user input and Python system libraries to perform file operations.

Features
Natural conversation (hi, hello, how are you, etc.)
AI-based understanding of commands
Create folders on the local computer
Find files in a given path
Move files between folders
Runs completely in the command line

Technologies Used
Python
OpenRouter API
Requests library
dotenv
OS module

API Used
OpenRouter API
Used to process natural language input
Converts user commands into structured instructions
Free AI model used: mistralai/mistral-7b-instruct
The API is used only for command understanding, not for file operations.

Libraries to Install
Run the following command before execution:
pip install requests python-dotenv

API Key Setup
Create an account at https://openrouter.ai
Generate an API key
Create a file named .env in the project folder

Add the following line:
    OPENROUTER_API_KEY=your_api_key_here
I didnot upload this file to GitHub.


How to Run the Project
Open terminal in the project directory
Run the program:
    python main.py
Start typing commands
Type exit to quit

Example Commands
Chat
hi
my name is abc
what is my name

File Operations
create a folder called reports
create a folder called data in C:\Temp
find all pdf files in C:\Users
move all pdf files to reports

Important Notes
This project works only in CLI
File operations are performed on the local system
Provided paths must already exist
Chat memory is active only during runtime

GitHub Instructions
Before pushing to GitHub:
Add .env to .gitignore
Do not upload API keys

Example .gitignore:
.env
__pycache__/


Conclusion
This project demonstrates how AI can be integrated with system automation using Python.
It combines natural language interaction with real file operations in a simple and effective way.