import json
from task import Task

class TaskManager:
    def __init__(self, file_path):
        self.file_path = file_path
        self.tasks = []
        self.load_tasks()

    def load_tasks(self):
        try:
            with open(self.file_path, "r") as file:
                data = json.load(file)
                for item in data:
                    self.tasks.append(
                        Task(item["id"], item["title"], item.get("completed", False))
                    )
        except (FileNotFoundError, json.JSONDecodeError):
            self.tasks = []

    def save_tasks(self):
        with open(self.file_path, "w") as file:
            json.dump([task.to_dict() for task in self.tasks], file, indent=2)

    def list_tasks(self):
        return self.tasks

    def add_task(self, title):
        new_id = len(self.tasks) + 1
        self.tasks.append(Task(new_id, title))
        self.save_tasks()

    def complete_task(self, task_id):
        for task in self.tasks:
            if task.task_id == task_id:
                task.completed = True
                self.save_tasks()
                return True
        return False

    def delete_task(self, task_id):
        for task in self.tasks:
            if task.task_id == task_id:
                self.tasks.remove(task)
                self._reassign_ids()
                self.save_tasks()
                return True
        return False

    def clear_tasks(self):
        self.tasks = []
        self.save_tasks()

    def _reassign_ids(self):
        for index, task in enumerate(self.tasks, start=1):
            task.task_id = index
