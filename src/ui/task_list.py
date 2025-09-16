# src/ui/task_list.py
import customtkinter as ctk
from datetime import datetime

class TaskList(ctk.CTkScrollableFrame):
    def __init__(self, master, delete_task_callback, toggle_completion_callback, **kwargs):
        super().__init__(master, **kwargs)
        self.grid_columnconfigure(0, weight=1)
        self.task_frames = {}
        self.delete_task_callback = delete_task_callback
        self.toggle_completion_callback = toggle_completion_callback
    
    def add_task(self, task_id, task_data, category):
        if category not in self.task_frames:
            category_frame = ctk.CTkFrame(self, fg_color="transparent")
            category_frame.grid_columnconfigure(0, weight=1)
            
            header = ctk.CTkLabel(category_frame, text=category, font=ctk.CTkFont(weight="bold"))
            header.grid(row=0, column=0, padx=10, pady=(10, 5), sticky="w")
            
            category_frame.grid(row=len(self.task_frames), column=0, padx=5, pady=(10, 0), sticky="ew")
            self.task_frames[category] = {"frame": category_frame, "tasks": {}}
        
        task_frame = ctk.CTkFrame(self.task_frames[category]["frame"], corner_radius=5)
        task_frame.grid_columnconfigure(1, weight=1)
        
        # Checkbox
        checkbox = ctk.CTkCheckBox(task_frame, text="", width=30, 
                                  command=lambda: self.toggle_completion_callback(task_id))
        if task_data['is_completed']:
            checkbox.select()
        checkbox.grid(row=0, column=0, padx=10, pady=5)
        
        # Task text
        text_color = "gray" if task_data['is_completed'] else None
        label = ctk.CTkLabel(task_frame, text=task_data['text'], anchor="w", text_color=text_color)
        if task_data['is_completed']:
            label.configure(font=ctk.CTkFont(overstrike=True))
        label.grid(row=0, column=1, padx=10, pady=5, sticky="ew")
        
        # Priority badge
        priority_colors = {
            "Low": "#28a745",
            "Medium": "#ffc107",
            "High": "#fd7e14", 
            "Critical": "#dc3545"
        }
        priority_text = f" {task_data['priority']} " if task_data['priority'] else ""
        priority_label = ctk.CTkLabel(task_frame, text=priority_text, 
                                     fg_color=priority_colors.get(task_data['priority'], "gray"),
                                     text_color="white", corner_radius=3)
        priority_label.grid(row=0, column=2, padx=5, pady=5)
        
        # Due date
        due_date_text = ""
        if task_data['due_date']:
            due_date = task_data['due_date']
            if isinstance(due_date, str):
                due_date = datetime.strptime(due_date, "%Y-%m-%d").date()
            due_date_text = due_date.strftime("%b %d")
        
        due_label = ctk.CTkLabel(task_frame, text=due_date_text, width=60)
        due_label.grid(row=0, column=3, padx=5, pady=5)
        
        # Delete button
        delete_btn = ctk.CTkButton(task_frame, text="X", width=30, height=30, 
                                  command=lambda: self.delete_task_callback(task_id))
        delete_btn.grid(row=0, column=4, padx=5, pady=5)
        
        task_frame.grid(row=len(self.task_frames[category]["tasks"]) + 1, column=0, padx=5, pady=(0, 5), sticky="ew")
        self.task_frames[category]["tasks"][task_id] = task_frame
    
    def clear_all_tasks(self):
        for category_data in self.task_frames.values():
            for task_frame in category_data["tasks"].values():
                task_frame.destroy()
            category_data["frame"].destroy()
        self.task_frames = {}