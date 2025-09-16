# src/core/data_manager.py
import json
import os
import uuid
from datetime import datetime

class DataManager:
    def __init__(self, data_dir="../data", filename="tasks.json"):
        self.data_path = os.path.join(os.path.dirname(__file__), data_dir, filename)
        os.makedirs(os.path.dirname(self.data_path), exist_ok=True)

    def load_tasks(self):
        if os.path.exists(self.data_path):
            with open(self.data_path, 'r') as file:
                try:
                    data = json.load(file)
                    # Handle legacy format (list of strings)
                    if data and isinstance(data[0], str):
                        # Convert old format to new format
                        new_data = []
                        for task_text in data:
                            new_data.append({
                                'id': str(uuid.uuid4()),
                                'text': task_text,
                                'is_completed': False,
                                'category': 'Uncategorized',
                                'due_date': None,
                                'priority': 'Medium'
                            })
                        self.save_tasks(new_data)  # Save in new format
                        return new_data
                    
                    # Convert due_date string back to datetime.date object if it exists
                    for task in data:
                        if task.get('due_date'):
                            task['due_date'] = datetime.strptime(task['due_date'], "%Y-%m-%d").date()
                    return data
                except json.JSONDecodeError:
                    return []
        return []

    def save_tasks(self, tasks):
        # Convert datetime.date objects to string for JSON serialization
        tasks_to_save = []
        for task in tasks:
            task_copy = task.copy()
            if task_copy.get('due_date'):
                task_copy['due_date'] = task_copy['due_date'].isoformat()
            tasks_to_save.append(task_copy)

        with open(self.data_path, 'w') as file:
            json.dump(tasks_to_save, file, indent=4)