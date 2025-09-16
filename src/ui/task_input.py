# src/ui/task_input.py
import customtkinter as ctk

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
        self.category_dropdown = ctk.CTkOptionMenu(self, variable=self.category_var, values=self.categories)
        self.category_dropdown.grid(row=0, column=2, padx=5, pady=5)
        
        # Add Button
        self.add_button = ctk.CTkButton(self, text="Add", width=50, command=self.add_task)
        self.add_button.grid(row=0, column=3, padx=(5, 10), pady=5)
        
        self.entry.bind("<Return>", lambda event: self.add_task())
    
    def add_task(self):
        task_text = self.entry.get().strip()
        category = self.category_var.get()
        if task_text:
            self.add_task_callback(task_text, category)
            self.entry.delete(0, ctk.END)