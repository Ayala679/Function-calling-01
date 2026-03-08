import os
import requests
import json
from dotenv import load_dotenv
import todo_service
from tools_module import tools_todo

load_dotenv()
api_key = os.getenv('GROQ_API_KEY')
url = "https://api.groq.com/openai/v1/chat/completions"
headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}

async def run_agent(user_query: str):
    messages = [{"role": "user", "content": user_query}]
    
    # שלב 1: זיהוי הפונקציה
    response = requests.post(url, headers=headers, json={
        "model": "llama-3.3-70b-versatile",
        "messages": messages,
        "tools": tools_todo,
        "tool_choice": "auto"
    })
    
    res_data = response.json()
    if 'error' in res_data:
        return f"שגיאה מ-Groq: {res_data['error']['message']}"

    message = res_data['choices'][0]['message']
    
    # שלב 2: הפעלת הפונקציה אם נדרש
    if message.get("tool_calls"):
        tool_call = message['tool_calls'][0]
        function_name = tool_call['function']['name']
        arguments = json.loads(tool_call['function']['arguments'])
        
        if function_name == "add_task":
            result = todo_service.add_task(**arguments)
        elif function_name == "get_tasks":
            result = todo_service.get_tasks()
        elif function_name == "delete_task":
            result = todo_service.delete_task(arguments['task_id'])
        else:
            result = "לא נמצאה פונקציה"

        messages.append(message)
        messages.append({
            "role": "tool",
            "tool_call_id": tool_call['id'],
            "content": json.dumps(result, ensure_ascii=False)
        })
        
        # שלב 3: ניסוח תשובה סופית
        final_res = requests.post(url, headers=headers, json={
            "model": "llama-3.3-70b-versatile",
            "messages": messages
        })
        return final_res.json()['choices'][0]['message']['content']
    
    return message['content']