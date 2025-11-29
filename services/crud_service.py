import json
import os
from typing import List, Optional
from models.task import Task

class TaskService:
    """Service layer for Task CRUD operations"""
    
    def __init__(self, storage_file: str = "tasks.json"):
        self.storage_file = storage_file
        self.tasks: List[Task] = []
        self.next_id = 1
        self._load_from_file()
    
    def _load_from_file(self):
        """Load tasks from JSON file"""
        if os.path.exists(self.storage_file):
            try:
                with open(self.storage_file, 'r') as f:
                    data = json.load(f)
                    self.tasks = [Task.from_dict(task) for task in data]
                    if self.tasks:
                        self.next_id = max(task.task_id for task in self.tasks) + 1
            except Exception as e:
                print(f"Error loading tasks: {e}")
                self.tasks = []
    
    def _save_to_file(self):
        """Save tasks to JSON file"""
        try:
            with open(self.storage_file, 'w') as f:
                json.dump([task.to_dict() for task in self.tasks], f, indent=2)
        except Exception as e:
            print(f"Error saving tasks: {e}")
    
    def create(self, title: str, description: str, category: str, priority: str) -> Task:
        """Create a new task"""
        if not title or not title.strip():
            raise ValueError("Title cannot be empty")
        
        if priority.lower() not in ['low', 'medium', 'high']:
            raise ValueError("Priority must be 'low', 'medium', or 'high'")
        
        task = Task(
            task_id=self.next_id,
            title=title.strip(),
            description=description.strip(),
            category=category.strip(),
            priority=priority.lower()
        )
        
        self.tasks.append(task)
        self.next_id += 1
        self._save_to_file()
        return task
    
    def get_all(self) -> List[Task]:
        """Get all tasks"""
        return self.tasks
    
    def get_by_id(self, task_id: int) -> Optional[Task]:
        """Get task by ID"""
        for task in self.tasks:
            if task.task_id == task_id:
                return task
        return None
    
    def update(self, task_id: int, title: str = None, description: str = None, 
               category: str = None, priority: str = None, status: str = None) -> Optional[Task]:
        """Update a task"""
        task = self.get_by_id(task_id)
        if not task:
            return None
        
        if title:
            task.title = title.strip()
        if description:
            task.description = description.strip()
        if category:
            task.category = category.strip()
        if priority:
            if priority.lower() not in ['low', 'medium', 'high']:
                raise ValueError("Priority must be 'low', 'medium', or 'high'")
            task.priority = priority.lower()
        if status:
            if status.lower() not in ['pending', 'in_progress', 'completed']:
                raise ValueError("Status must be 'pending', 'in_progress', or 'completed'")
            task.status = status.lower()
        
        self._save_to_file()
        return task
    
    def delete(self, task_id: int) -> bool:
        """Delete a task"""
        task = self.get_by_id(task_id)
        if task:
            self.tasks.remove(task)
            self._save_to_file()
            return True
        return False
    
    def search_by_category(self, category: str) -> List[Task]:
        """Search tasks by category"""
        return [task for task in self.tasks if task.category.lower() == category.lower()]
    
    def search_by_status(self, status: str) -> List[Task]:
        """Search tasks by status"""
        return [task for task in self.tasks if task.status.lower() == status.lower()]