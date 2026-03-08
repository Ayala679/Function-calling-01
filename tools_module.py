# tools_module.py

tools_todo = [
    {
        "type": "function",
        "function": {
            "name": "add_task",
            "description": "הוספת משימה חדשה למערכת",
            "parameters": {
                "type": "object",
                "properties": {
                    "title": {"type": "string", "description": "כותרת המשימה"},
                    "description": {"type": "string", "description": "תיאור המשימה"},
                    "task_type": {"type": "string", "description": "סוג המשימה (עבודה, אישי)"},
                    "start_date": {"type": "string", "description": "תאריך התחלה"},
                    "end_date": {"type": "string", "description": "תאריך סיום"},
                    "status": {"type": "string", "description": "סטטוס המשימה"}
                },
                "required": ["title", "description", "task_type", "start_date", "end_date", "status"],
                "additionalProperties": False
            },
            "strict": True
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_tasks",
            "description": "שליפת רשימת כל המשימות הקיימות",
            "parameters": {
                "type": "object",
                "properties": {
                    "include_all": {
                        "type": "boolean",
                        "description": "Whether to include all tasks"
                    }
                },
                "required": ["include_all"],
                "additionalProperties": False
            },
            "strict": True
        }
    },
    {
        "type": "function",
        "function": {
            "name": "delete_task",
            "description": "מחיקת משימה לפי מספר מזהה (ID)",
            "parameters": {
                "type": "object",
                "properties": {
                    "task_id": {"type": "integer", "description": "מספר המזהה של המשימה למחיקה"}
                },
                "required": ["task_id"],
                "additionalProperties": False
            },
            "strict": True
        }
    }
]