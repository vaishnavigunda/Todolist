import tkinter as tk
from tkinter import messagebox, ttk
import random

class ToDoList:
    def __init__(self):  # Fixed the double underscore for __init__
        self.tasks = []

    def add_task(self, task):
        self.tasks.append({"task": task, "completed": False})

    def display_tasks(self):
        return self.tasks

    def complete_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index]["completed"] = True
            return "Task completed! You're doing great!"
        return "Invalid task number. Please try again."

    def productivity_analysis(self):
        total_tasks = len(self.tasks)
        if total_tasks == 0:
            return "No tasks added yet."

        completed_tasks = sum(task["completed"] for task in self.tasks)
        completion_rate = completed_tasks / total_tasks
        return f"Completion rate: {completion_rate * 100:.2f}%"

    def motivate(self, name):
        if not self.tasks:
            return f"Hello {name}! Add some tasks to get started on your journey!"
            
        completion_rate = sum(task["completed"] for task in self.tasks) / len(self.tasks)
        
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

class ToDoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List App")
        self.root.geometry("600x500")
        
        self.todo_list = ToDoList()
        
        # Name Entry
        self.name_label = tk.Label(root, text="Enter your name:", font=('Arial', 12))
        self.name_label.pack(pady=5)
        
        self.name_entry = tk.Entry(root, font=('Arial', 12))
        self.name_entry.pack(pady=5)
        
        # Task Entry
        self.task_label = tk.Label(root, text="Enter task:", font=('Arial', 12))
        self.task_label.pack(pady=5)
        
        self.task_entry = tk.Entry(root, font=('Arial', 12))
        self.task_entry.pack(pady=5)
        
        # Buttons Frame
        self.buttons_frame = tk.Frame(root)
        self.buttons_frame.pack(pady=10)
        
        self.add_button = tk.Button(self.buttons_frame, text="Add Task", command=self.add_task, bg='lightblue')
        self.add_button.grid(row=0, column=0, padx=5)
        
        self.complete_button = tk.Button(self.buttons_frame, text="Complete Task", command=self.complete_task, bg='lightgreen')
        self.complete_button.grid(row=0, column=1, padx=5)
        
        self.analyze_button = tk.Button(self.buttons_frame, text="Productivity", command=self.productivity_analysis, bg='lightyellow')
        self.analyze_button.grid(row=0, column=2, padx=5)
        
        self.motivate_button = tk.Button(self.buttons_frame, text="Motivate Me!", command=self.motivate, bg='pink')
        self.motivate_button.grid(row=0, column=3, padx=5)
        
        # Task List
        self.task_tree = ttk.Treeview(root, columns=('Status', 'Task'), show='headings')
        self.task_tree.heading('Status', text='Status')
        self.task_tree.heading('Task', text='Task')
        self.task_tree.column('Status', width=100, anchor='center')
        self.task_tree.column('Task', width=400, anchor='w')
        self.task_tree.pack(pady=10)
        
        # Status Bar
        self.status_var = tk.StringVar()
        self.status_bar = tk.Label(root, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W, font=('Arial', 10))
        self.status_bar.pack(fill=tk.X, side=tk.BOTTOM)
        
        self.update_task_list()
    
    def add_task(self):
        task = self.task_entry.get()
        if task:
            self.todo_list.add_task(task)
            self.task_entry.delete(0, tk.END)
            self.update_task_list()
            self.status_var.set("Task added successfully!")
        else:
            messagebox.showwarning("Warning", "Please enter a task.")
    
    def complete_task(self):
        selected_item = self.task_tree.selection()
        if selected_item:
            index = int(self.task_tree.index(selected_item[0]))
            result = self.todo_list.complete_task(index)
            self.update_task_list()
            self.status_var.set(result)
        else:
            messagebox.showwarning("Warning", "Please select a task to complete.")
    
    def productivity_analysis(self):
        result = self.todo_list.productivity_analysis()
        messagebox.showinfo("Productivity Analysis", result)
    
    def motivate(self):
        name = self.name_entry.get() or "Friend"
        message = self.todo_list.motivate(name)
        messagebox.showinfo("Motivation", message)
    
    def update_task_list(self):
        # Clear current items
        for item in self.task_tree.get_children():
            self.task_tree.delete(item)
            
        # Add all tasks
        tasks = self.todo_list.display_tasks()
        for task in tasks:
            status = "Done" if task["completed"] else "Pending"
            self.task_tree.insert('', 'end', values=(status, task['task']))

if __name__ == "__main__":  # Fixed the double underscore for __name__
    root = tk.Tk()
    app = ToDoApp(root)
    root.mainloop()