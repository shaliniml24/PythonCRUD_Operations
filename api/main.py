from fastapi import FastAPI, HTTPException, status
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from typing import Optional, List
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from services.crud_service import TaskService

# Initialize FastAPI app
app = FastAPI(
    title="Task Management API",
    description="A RESTful API for managing tasks with CRUD operations",
    version="1.0.0"
)

# Initialize service
task_service = TaskService()

# Pydantic models for request/response validation
class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200, description="Task title")
    description: str = Field(..., min_length=1, description="Task description")
    category: str = Field(..., min_length=1, description="Task category")
    priority: str = Field(..., pattern="^(low|medium|high)$", description="Task priority")
    
    class Config:
        json_schema_extra = {
            "example": {
                "title": "Complete project documentation",
                "description": "Write comprehensive API documentation",
                "category": "Work",
                "priority": "high"
            }
        }

class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = Field(None, min_length=1)
    category: Optional[str] = Field(None, min_length=1)
    priority: Optional[str] = Field(None, pattern="^(low|medium|high)$")
    status: Optional[str] = Field(None, pattern="^(pending|in_progress|completed)$")
    
    class Config:
        json_schema_extra = {
            "example": {
                "title": "Updated task title",
                "status": "in_progress"
            }
        }

class TaskResponse(BaseModel):
    task_id: int
    title: str
    description: str
    category: str
    priority: str
    status: str
    created_at: str

# API Routes

@app.get("/", tags=["Root"])
async def root():
    """Welcome endpoint"""
    return {
        "message": "Welcome to Task Management API",
        "version": "1.0.0",
        "endpoints": {
            "docs": "/docs",
            "tasks": "/tasks"
        }
    }

@app.post("/tasks", response_model=TaskResponse, status_code=status.HTTP_201_CREATED, tags=["Tasks"])
async def create_task(task: TaskCreate):
    """
    Create a new task
    
    - **title**: Task title (required)
    - **description**: Task description (required)
    - **category**: Task category (required)
    - **priority**: Priority level - low, medium, or high (required)
    """
    try:
        new_task = task_service.create(
            title=task.title,
            description=task.description,
            category=task.category,
            priority=task.priority
        )
        return new_task.to_dict()
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

@app.get("/tasks", response_model=List[TaskResponse], tags=["Tasks"])
async def get_all_tasks():
    """
    Get all tasks
    
    Returns a list of all tasks in the system
    """
    tasks = task_service.get_all()
    return [task.to_dict() for task in tasks]

@app.get("/tasks/{task_id}", response_model=TaskResponse, tags=["Tasks"])
async def get_task(task_id: int):
    """
    Get a specific task by ID
    
    - **task_id**: The ID of the task to retrieve
    """
    task = task_service.get_by_id(task_id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with ID {task_id} not found"
        )
    return task.to_dict()

@app.put("/tasks/{task_id}", response_model=TaskResponse, tags=["Tasks"])
async def update_task(task_id: int, task_update: TaskUpdate):
    """
    Update an existing task
    
    - **task_id**: The ID of the task to update
    - **title**: New title (optional)
    - **description**: New description (optional)
    - **category**: New category (optional)
    - **priority**: New priority (optional)
    - **status**: New status (optional)
    """
    existing_task = task_service.get_by_id(task_id)
    if not existing_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with ID {task_id} not found"
        )
    
    try:
        updated_task = task_service.update(
            task_id=task_id,
            title=task_update.title,
            description=task_update.description,
            category=task_update.category,
            priority=task_update.priority,
            status=task_update.status
        )
        return updated_task.to_dict()
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

@app.delete("/tasks/{task_id}", status_code=status.HTTP_200_OK, tags=["Tasks"])
async def delete_task(task_id: int):
    """
    Delete a task
    
    - **task_id**: The ID of the task to delete
    """
    task = task_service.get_by_id(task_id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with ID {task_id} not found"
        )
    
    success = task_service.delete(task_id)
    if success:
        return {
            "message": f"Task {task_id} deleted successfully",
            "task_id": task_id
        }
    else:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to delete task"
        )

@app.get("/tasks/search/category/{category}", response_model=List[TaskResponse], tags=["Search"])
async def search_by_category(category: str):
    """
    Search tasks by category
    
    - **category**: Category name to search for
    """
    tasks = task_service.search_by_category(category)
    if not tasks:
        return []
    return [task.to_dict() for task in tasks]

@app.get("/tasks/search/status/{status}", response_model=List[TaskResponse], tags=["Search"])
async def search_by_status(status: str):
    """
    Search tasks by status
    
    - **status**: Status to search for (pending, in_progress, completed)
    """
    if status not in ['pending', 'in_progress', 'completed']:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Status must be 'pending', 'in_progress', or 'completed'"
        )
    
    tasks = task_service.search_by_status(status)
    if not tasks:
        return []
    return [task.to_dict() for task in tasks]

@app.get("/health", tags=["Health"])
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "total_tasks": len(task_service.get_all())
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)