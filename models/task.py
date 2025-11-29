from datetime import datetime
from typing import Optional

class Task:
    """Task entity with validation and business logic"""
    
    def __init__(
        self,
        task_id: int,
        title: str,
        description: str,
        category: str,
        priority: str,
        status: str = "pending",
        created_at: Optional[str] = None
    ):
        self.task_id = task_id
        self.title = title
        self.description = description
        self.category = category
        self.priority = priority
        self.status = status
        self.created_at = created_at or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def to_dict(self):
        """Convert task object to dictionary"""
        return {
            "task_id": self.task_id,
            "title": self.title,
            "description": self.description,
            "category": self.category,
            "priority": self.priority,
            "status": self.status,
            "created_at": self.created_at
        }
    
    @staticmethod
    def from_dict(data: dict):
        """Create task object from dictionary"""
        return Task(
            task_id=data["task_id"],
            title=data["title"],
            description=data["description"],
            category=data["category"],
            priority=data["priority"],
            status=data.get("status", "pending"),
            created_at=data.get("created_at")
        )
    
    def __str__(self):
        return f"Task #{self.task_id}: {self.title} [{self.status}] - {self.priority} priority"
    
    def __repr__(self):
        return f"Task(id={self.task_id}, title='{self.title}', status='{self.status}')"