import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("OPENROUTER_API_KEY")

API_URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL = "mistralai/mistral-7b-instruct"

def call_ai(prompt):
    r = requests.post(
        API_URL,
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": MODEL,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.3
        },
        timeout=30
    )
    return r.json()["choices"][0]["message"]["content"]

def ai_router(user_text):
    prompt = f"""
You are an assistant.

If the user is chatting (hi, hello, how are you, etc),
reply naturally in plain text.

If the user wants a file operation, return ONLY JSON.

File actions:
find_files
create_folder
move_files

JSON format:
{{
  "action":"",
  "file_type":"",
  "path":"",
  "folder":""
}}

User input: {user_text}
"""
    reply = call_ai(prompt)

    if "{" in reply and "action" in reply:
        reply = reply[reply.find("{"):reply.rfind("}") + 1]
        return json.loads(reply), None
    else:
        return None, reply

def find_files(ext, path):
    if not path or not os.path.exists(path):
        print("Invalid path")
        return
    for root, _, files in os.walk(path):
        for f in files:
            if f.lower().endswith(ext):
                print(os.path.join(root, f))

def create_folder(name, base_path=None):
    if base_path and os.path.exists(base_path):
        full_path = os.path.join(base_path, name)
    else:
        desktop = os.path.join(os.path.expanduser("~"), "Desktop")
        full_path = os.path.join(desktop, name)

    os.makedirs(full_path, exist_ok=True)
    print("Folder created at:", full_path)

def move_files(ext, folder):
    desktop = os.path.join(os.path.expanduser("~"), "Desktop")
    dest = os.path.join(desktop, folder)
    os.makedirs(dest, exist_ok=True)

    count = 0
    for f in os.listdir(desktop):
        if f.lower().endswith(ext):
            os.rename(os.path.join(desktop, f), os.path.join(dest, f))
            count += 1

    print("Moved", count, "files to", dest)

print("Assistant")
print("Type 'exit' to quit\n")

while True:
    user = input("You: ")
    if user.lower() == "exit":
        break

    data, chat_reply = ai_router(user)

    if chat_reply:
        print("Assistant:", chat_reply)

    elif data:
        act = data.get("action")

        if act == "find_files":
            find_files(data.get("file_type"), data.get("path"))

        elif act == "create_folder":
            create_folder(data.get("folder"), data.get("path"))

        elif act == "move_files":
            move_files(data.get("file_type"), data.get("folder"))

        else:
            print("Assistant: I did not understand that file command.")