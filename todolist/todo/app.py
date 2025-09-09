from flask import Flask, jsonify, request, render_template
from todo_backend import ToDoList
import random
import os

app = Flask(__name__)
todo_list = ToDoList()

# Route to serve the frontend HTML
@app.route('/')
def index():
    return render_template('index.html')

# API Routes
@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    return jsonify(todo_list.get_tasks())

@app.route('/api/tasks', methods=['POST'])
def add_task():
    task = request.json.get('task')
    if task:
        todo_list.add_task(task)
        return jsonify({"message": "Task added successfully!"}), 201
    return jsonify({"error": "Task cannot be empty"}), 400

@app.route('/api/tasks/<int:index>/complete', methods=['PUT'])
def complete_task(index):
    result = todo_list.complete_task(index)
    if "Invalid" in result:
        return jsonify({"error": result}), 400
    return jsonify({"message": result})

@app.route('/api/productivity', methods=['GET'])
def get_productivity():
    productivity = todo_list.get_productivity()
    if isinstance(productivity, str):
        return jsonify({"message": productivity})
    return jsonify({"completion_rate": productivity})

@app.route('/api/motivate', methods=['GET'])
def motivate():
    name = request.args.get('name', 'Friend')
    return jsonify({"message": todo_list.get_motivation(name)})

if __name__ == '__main__':
    app.run(debug=True)