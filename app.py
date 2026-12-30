"""Small demo task tracker. No external dependencies."""

def add_task(tasks, title):
    title = title.strip()
    if not title:
        raise ValueError('Task title cannot be empty')
    task = {'id': len(tasks) + 1, 'title': title, 'done': False}
    tasks.append(task)
    return task


def complete_task(tasks, task_id):
    for task in tasks:
        if task['id'] == task_id:
            task['done'] = True
            return task
    raise ValueError('Task not found')


if __name__ == '__main__':
    tasks = []
    add_task(tasks, 'Create GitHub repository')
    add_task(tasks, 'Run dummy tests')
    complete_task(tasks, 1)
    for task in tasks:
        print(f"[{'x' if task['done'] else ' '}] {task['id']}: {task['title']}")
