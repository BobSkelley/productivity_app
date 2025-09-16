# src/ui/filter_bar.py
import customtkinter as ctk

class FilterBar(ctk.CTkFrame):
    def __init__(self, master, categories, filter_callback, **kwargs):
        super().__init__(master, **kwargs)
        self.filter_callback = filter_callback
        self.categories = ["All"] + categories
        
        # Category Filter
        ctk.CTkLabel(self, text="Filter by Category:").grid(row=0, column=0, padx=(10, 5), pady=5)
        self.category_var = ctk.StringVar(value="All")
        self.category_dropdown = ctk.CTkOptionMenu(self, variable=self.category_var, values=self.categories, command=self.apply_filters)
        self.category_dropdown.grid(row=0, column=1, padx=5, pady=5)
        
        # Completion Status Filter
        ctk.CTkLabel(self, text="Filter by Status:").grid(row=0, column=2, padx=(20, 5), pady=5)
        self.status_var = ctk.StringVar(value="All")
        self.status_dropdown = ctk.CTkOptionMenu(self, variable=self.status_var, values=["All", "Completed", "Pending"], command=self.apply_filters)
        self.status_dropdown.grid(row=0, column=3, padx=5, pady=5)
    
    def apply_filters(self, *args):
        self.filter_callback(self.category_var.get(), self.status_var.get())