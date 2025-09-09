import random

class ToDoList:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append({"task": task, "completed": False})

    def get_tasks(self):
        return self.tasks

    def complete_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index]["completed"] = True
            return "Task completed! You're doing great!"
        return "Invalid task number. Please try again."

    def get_productivity(self):
        total_tasks = len(self.tasks)
        if total_tasks == 0:
            return "No tasks added yet."

        completed_tasks = sum(task["completed"] for task in self.tasks)
        completion_rate = completed_tasks / total_tasks
        return completion_rate

    def get_motivation(self, name):
        if not self.tasks:
            return f"Hello {name}! Add some tasks to get started on your journey!"
            
        completion_rate = self.get_productivity()
        
        if completion_rate >= 0.8:
            messages = [
                f"{name}, Keep up the fantastic work!",
                f"Wow, {name}! Your dedication is truly inspiring. Keep going strong!",
                f"Incredible job, {name}! Your consistency is paving the way for success!"
            ]
        elif 0.6 <= completion_rate < 0.8:
            messages = [
                f"Great job, {name}! You're well on your way to reaching your goals!",
                f"{name}, your progress is impressive.",
                f"{name}, each task completed is a step closer to your dreams."
            ]
        elif 0.4 <= completion_rate < 0.6:
            messages = [
                f"Don't stop now, {name}! You're doing good, but there's more to accomplish!",
                f"{name}, you're making steady progress. Keep challenging yourself!",
                f"Stay focused, {name}! Your efforts are laying the foundation for success."
            ]
        elif 0.2 <= completion_rate < 0.4:
            messages = [
                f"You've got this, {name}! Keep pushing forward!",
                f"{name}, every small task completed is a victory. Keep moving towards your goals!",
                f"Stay motivated, {name}! Your perseverance will lead to great achievements."
            ]
        else:
            messages = [
                f"Don't worry, {name}. Everyone has off days. Tomorrow is a new opportunity!",
                f"{name}, even small steps forward are progress. Keep moving at your own pace!",
                f"Keep your head up, {name}. Challenges are temporary, but your determination is permanent."
            ]

        return random.choice(messages)