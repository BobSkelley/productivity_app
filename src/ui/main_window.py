# src/ui/main_window.py
import customtkinter as ctk
from .task_input import TaskInput
from .task_list import TaskList
from .filter_bar import FilterBar
from core.data_manager import DataManager
from core.ai_client import AIClient
import tkinter.messagebox as messagebox
import uuid

class MainWindow(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("AI Productivity Planner")
        self.geometry("1200x700")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)  # Changed to row 2 for new filter bar
        
        self.data_manager = DataManager()
        self.ai_client = AIClient()
        self.saved_tasks = self.data_manager.load_tasks()
        self.default_categories = ["Work", "Personal", "School", "Health", "Errands", "Uncategorized"]
        
        # Button frame
        self.button_frame = ctk.CTkFrame(self)
        self.button_frame.grid(row=0, column=0, padx=20, pady=(20, 0), sticky="ew")
        self.button_frame.grid_columnconfigure(0, weight=1)
        
        # Task input
        self.task_input = TaskInput(self.button_frame, add_task_callback=self.add_task, categories=self.default_categories)
        self.task_input.grid(row=0, column=0, padx=0, pady=(0, 10), sticky="ew")
        
        # Action buttons frame
        self.action_buttons_frame = ctk.CTkFrame(self.button_frame, fg_color="transparent")
        self.action_buttons_frame.grid(row=1, column=0, sticky="w")
        
        self.sort_button = ctk.CTkButton(self.action_buttons_frame, text="AI Sort Tasks", command=self.sort_tasks)
        self.sort_button.grid(row=0, column=0, padx=(0, 10), pady=(0, 10))
        
        self.delete_all_button = ctk.CTkButton(self.action_buttons_frame, text="Delete All Tasks", 
                                              fg_color="#d9534f", hover_color="#c9302c",
                                              command=self.confirm_delete_all)
        self.delete_all_button.grid(row=0, column=1, padx=0, pady=(0, 10))
        
        # Filter bar
        self.filter_bar = FilterBar(self, categories=self.default_categories, filter_callback=self.apply_filters)
        self.filter_bar.grid(row=1, column=0, padx=20, pady=(10, 5), sticky="ew")
        
        # Task list
        self.task_list = TaskList(self, delete_task_callback=self.delete_task, toggle_completion_callback=self.toggle_completion)
        self.task_list.grid(row=2, column=0, padx=20, pady=(5, 20), sticky="nsew")
        
        # Current filter state
        self.current_category_filter = "All"
        self.current_status_filter = "All"
        self.current_priority_filter = "All"
        
        # Load saved tasks
        self.refresh_task_list()
    
    def add_task(self, task_text, category, priority, due_date):
        new_task = {
            'id': str(uuid.uuid4()),
            'text': task_text,
            'is_completed': False,
            'category': category,
            'due_date': due_date,
            'priority': priority
        }
        self.saved_tasks.append(new_task)
        self.data_manager.save_tasks(self.saved_tasks)
        self.refresh_task_list()
    
    def delete_task(self, task_id):
        self.saved_tasks = [task for task in self.saved_tasks if task['id'] != task_id]
        self.data_manager.save_tasks(self.saved_tasks)
        self.refresh_task_list()
    
    def toggle_completion(self, task_id):
        for task in self.saved_tasks:
            if task['id'] == task_id:
                task['is_completed'] = not task['is_completed']
                break
        self.data_manager.save_tasks(self.saved_tasks)
        self.refresh_task_list()
    
    def apply_filters(self, category_filter, priority_filter, status_filter):
        self.current_category_filter = category_filter
        self.current_priority_filter = priority_filter
        self.current_status_filter = status_filter
        self.refresh_task_list()

    def get_filtered_tasks(self):
        filtered_tasks = self.saved_tasks.copy()
        
        # Apply category filter
        if self.current_category_filter != "All":
            filtered_tasks = [task for task in filtered_tasks if task['category'] == self.current_category_filter]
        
        # Apply priority filter
        if self.current_priority_filter != "All":
            filtered_tasks = [task for task in filtered_tasks if task['priority'] == self.current_priority_filter]
        
        # Apply status filter
        if self.current_status_filter == "Completed":
            filtered_tasks = [task for task in filtered_tasks if task['is_completed']]
        elif self.current_status_filter == "Pending":
            filtered_tasks = [task for task in filtered_tasks if not task['is_completed']]
        
        return filtered_tasks
    
    def confirm_delete_all(self):
        if self.saved_tasks:
            result = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete ALL tasks?")
            if result:
                self.delete_all_tasks()
    
    def delete_all_tasks(self):
        self.saved_tasks = []
        self.data_manager.save_tasks(self.saved_tasks)
        self.refresh_task_list()
    
    def sort_tasks(self):
        if self.saved_tasks:
            # For now, use simple alphabetical sort. Will be replaced with AI sort later.
            self.saved_tasks.sort(key=lambda x: x['text'].lower())
            self.data_manager.save_tasks(self.saved_tasks)
            self.refresh_task_list()
    
    def refresh_task_list(self):
        self.task_list.clear_all_tasks()
        filtered_tasks = self.get_filtered_tasks()
        
        # Group tasks by category for display
        tasks_by_category = {}
        for task in filtered_tasks:
            if task['category'] not in tasks_by_category:
                tasks_by_category[task['category']] = []
            tasks_by_category[task['category']].append(task)
        
        # Add tasks to the list, grouped by category
        for category, tasks_in_category in tasks_by_category.items():
            for task in tasks_in_category:
                self.task_list.add_task(task['id'], task, category)