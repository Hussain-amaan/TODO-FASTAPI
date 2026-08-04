from src.tasks.dtos import TaskSchema
from sqlalchemy.orm import Session
from src.tasks.models import TaskModel
from fastapi import HTTPException
from src.users.models import usermodel

def create_task(body:TaskSchema,db:Session , user:usermodel):
    data= body.model_dump() 
    new_task=TaskModel(title = data["title"],
                       description = data["description"],
                       is_completed = data["is_completed"],
                       user_id = user.id)

    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task


def get_tasks(db:Session , user:usermodel):
    tasks = db.query(TaskModel).filter(TaskModel.user_id == user.id).all()
    return tasks

def get_one_task(task_id: int , db:Session):
    one_task=db.query(TaskModel).get(task_id)
    if not one_task:
        return HTTPException(404,detail="Task id is incorrect")
    
    return one_task

def update_task(body:TaskSchema ,task_id:int , db:Session , user:usermodel):
    one_task:TaskModel = db.query(TaskModel).get(task_id)
    if not one_task:
        return HTTPException(404,detail="Task id is incorrect")
    if one_task.user_id != user.id:
        return HTTPException(401,detail="You are not allowed to update This Task")

    one_task.title = body.title
    one_task.description = body.description
    one_task.is_completed = body.is_completed

    body=body.model_dump()

    for field,value in body.items():
        setattr(one_task,field,value) 

    return  one_task



def delete_task(task_id:int , db:Session , user:usermodel):
    one_task:TaskModel = db.query(TaskModel).get(task_id)
    if not one_task:
        return HTTPException(404,detail="Task id is incorrect")

    if one_task.user_id != user.id:
        return HTTPException(401,detail="You are not allowed to delete This Task") 

    db.delete(one_task)
    db.commit()

    return None
    


    

