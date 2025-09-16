# src/ui/task_input.py
import customtkinter as ctk
from tkcalendar import DateEntry
from datetime import datetime

class TaskInput(ctk.CTkFrame):
    def __init__(self, master, add_task_callback, categories, **kwargs):
        super().__init__(master, **kwargs)
        self.add_task_callback = add_task_callback
        self.categories = categories
        
        self.grid_columnconfigure(1, weight=1)
        
        # Task Entry
        self.entry = ctk.CTkEntry(self, placeholder_text="Enter a new task...")
        self.entry.grid(row=0, column=1, padx=(10, 5), pady=5, sticky="ew")
        
        # Category Dropdown
        self.category_var = ctk.StringVar(value="Uncategorized")
        self.category_dropdown = ctk.CTkOptionMenu(self, variable=self.category_var, values=self.categories, width=120)
        self.category_dropdown.grid(row=0, column=2, padx=5, pady=5)
        
        # Priority Dropdown
        self.priority_var = ctk.StringVar(value="Medium")
        self.priority_dropdown = ctk.CTkOptionMenu(self, variable=self.priority_var, values=["Low", "Medium", "High", "Critical"], width=100)
        self.priority_dropdown.grid(row=0, column=3, padx=5, pady=5)
        
        # Due Date Entry (using tkcalendar for better date picking)
        self.due_date_var = ctk.StringVar(value="")
        self.due_date_entry = ctk.CTkEntry(self, textvariable=self.due_date_var, placeholder_text="YYYY-MM-DD", width=110)
        self.due_date_entry.grid(row=0, column=4, padx=5, pady=5)
        
        # Add Button
        self.add_button = ctk.CTkButton(self, text="Add", width=50, command=self.add_task)
        self.add_button.grid(row=0, column=5, padx=(5, 10), pady=5)
        
        self.entry.bind("<Return>", lambda event: self.add_task())
    
    def add_task(self):
        task_text = self.entry.get().strip()
        category = self.category_var.get()
        priority = self.priority_var.get()
        due_date_str = self.due_date_var.get().strip()
        
        due_date = None
        if due_date_str:
            try:
                due_date = datetime.strptime(due_date_str, "%Y-%m-%d").date()
            except ValueError:
                # If date format is invalid, treat as no due date
                due_date = None
                self.due_date_var.set("")
        
        if task_text:
            self.add_task_callback(task_text, category, priority, due_date)
            self.entry.delete(0, ctk.END)
            self.due_date_var.set("")