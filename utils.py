tasks = []

def add_task(task):
    tasks.append(task)
    return f"Task added: {task}"

def get_tasks():
    if not tasks:
        return ["No tasks yet."]
    return tasks
