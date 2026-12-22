from fastapi import APIRouter , HTTPException ,status,Depends
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.core.auth import get_current_user , require_create,require_delete,require_edit,require_view , AuthUser
from app.models.task import Task
from app.schemas.task import TaskCreate,TaskResponse,TaskUpdate,TaskStatusUpdate


router = APIRouter(prefix="/api/tasks",tags=["tasks"])

@router.get(path="",response_model=List[TaskResponse])
def list_tasks(user:AuthUser=Depends(require_view),db:Session= Depends(get_db)):
    tasks = db.query(Task).filter(Task.org_id == user.org_id).all()
    return tasks

@router.post(path="",response_model=TaskResponse)
def creat_task(task_data : TaskCreate,user:AuthUser=Depends(require_create),db:Session= Depends(get_db)):
    task = Task(
        title = task_data.title,
        description = task_data.description,
        status = task_data.status,
        org_id = user.org_id,
        created_by = user.user_id
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


@router.get(path="/{tast_id}",response_model=TaskResponse)
def list_task(task_id :str,user:AuthUser=Depends(require_view),db:Session= Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id , Task.org_id == user.org_id).first()

    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Task Not Found")
    return task

@router.put(path="/{tast_id}",response_model=TaskResponse)
def update_task(task_id :str,task_data : TaskUpdate,user:AuthUser=Depends(require_edit),db:Session= Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id , Task.org_id == user.org_id).first()

    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Task Not Found")

    if task_data.title is not None:
        task.title = task_data.title
    if task_data.description is not None:
        task.description = task_data.description
    if task_data.status is not None:
        task.status = task_data.status

    db.commit()
    db.refresh(task)

    return task;

@router.put(path="/{tast_id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id :str,user:AuthUser=Depends(require_delete),db:Session= Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id , Task.org_id == user.org_id).first()

    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Task Not Found")
    db.delete(task)
    db.commit()
    db.refresh(task)

    return None;


    


