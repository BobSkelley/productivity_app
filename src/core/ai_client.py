# src/core/ai_client.py
from transformers import pipeline

class AIClient:
    def __init__(self):
        # Using a small, fast model for text classification (e.g., sentiment) as a proxy for priority
        self.pipe = pipeline("text-classification", model="distilbert-base-uncased-finetuned-sst-2-english", device=0)  # device=0 for GPU

    def prioritize_task(self, task_text):
        # Use sentiment as a simple proxy for urgency/priority (positive = less urgent? negative = more urgent?)
        result = self.pipe(task_text)[0]
        # Invert sentiment score for priority: negative sentiment (LABEL_0) gets higher priority
        priority_score = 1 - result['score'] if result['label'] == 'NEGATIVE' else result['score']
        return priority_score

    def sort_tasks(self, tasks):
        # Create a list of tuples (task, priority_score)
        task_priorities = [(task, self.prioritize_task(task)) for task in tasks]
        # Sort by priority_score descending (higher score = higher priority)
        sorted_tasks = sorted(task_priorities, key=lambda x: x[1], reverse=True)
        return [task for task, score in sorted_tasks]