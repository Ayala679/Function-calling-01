tasks = []
task_id_counter = 1

def get_tasks():
    return tasks

def add_task(title, description, task_type, start_date, end_date, status="פתוח"):
    global task_id_counter
    new_task = {
        "id": task_id_counter,
        "title": title,
        "description": description,
        "type": task_type,
        "start_date": start_date,
        "end_date": end_date,
        "status": status
    }
    tasks.append(new_task)
    task_id_counter += 1
    return new_task

def delete_task(task_id):
    global tasks
    initial_len = len(tasks)
    tasks = [t for t in tasks if t["id"] != task_id]
    return {"success": len(tasks) < initial_len}