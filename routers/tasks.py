from fastapi import HTTPException
from typing import Optional
from fastapi import APIRouter
from routers.auth import get_current_user, get_db
from sqlalchemy.orm import Session
from fastapi.params import Depends
from models import User, Task
from schemas import TaskCreate, TaskUpdate

router = APIRouter()

@router.post("/tasks")
def tasks_post(task: TaskCreate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    new_task = Task(name=task.name, user_id=user.id)
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return {"message": f"Task was uploaded successfully, id: {new_task.id}"}

@router.get("/tasks")
def get_all_user_tasks(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    tasks = db.query(Task).filter(Task.user_id==user.id).all()
    return tasks

@router.delete("/tasks/{id}")
def tasks_delete(id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    task = db.query(Task).filter(Task.id==id).first()
    db.delete(task)
    db.commit()
    return {"message": "Task was deleted successfully"}

@router.patch("/tasks/{id}")
def tasks_update(id: int, data: TaskUpdate,db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    task = db.query(Task).filter(Task.id == id, Task.user_id == user.id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task was not found")
    if data.name is not None:
        task.name = data.name
    if data.status is not None:
        task.completed = data.status
    db.commit()
    db.refresh(task)
    return {"message": "Task was updated successfully"}