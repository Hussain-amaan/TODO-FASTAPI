from fastapi import APIRouter,Depends , status
from src.tasks import controller
from src.tasks.dtos import TaskSchema , TaskResponseSchema
from src.utils.db import get_db
from typing import List
from sqlalchemy.orm import Session
from src.utils.helpers import is_authenticated
from src.users.models import usermodel

Task_Routes=APIRouter(prefix="/tasks")


@Task_Routes.post("/create", response_model= TaskResponseSchema ,status_code=status.HTTP_201_CREATED)
def create_task(body:TaskSchema, db:Session = Depends(get_db),user = Depends(is_authenticated)):
    return controller.create_task(body,db,user)


@Task_Routes.get("/all_taks", response_model=list[TaskResponseSchema] ,status_code=status.HTTP_200_OK)
def get_all_task(db:Session = Depends(get_db),user = Depends(is_authenticated)):
    return controller.get_tasks(db , user)


@Task_Routes.get("/one_task/{task_id}",response_model= TaskResponseSchema , status_code=status.HTTP_200_OK)
def get_one_task(task_id: int , db:Session = Depends(get_db),user = Depends(is_authenticated)):

    return controller.get_one_task(task_id,db)


@Task_Routes.put("/update_task/{task_id}" ,response_model= TaskResponseSchema ,  status_code=status.HTTP_201_CREATED)
def update_task(body: TaskSchema , task_id:int ,db:Session = Depends(get_db),user = Depends(is_authenticated)):
    return controller.update_task(body , task_id , db , user )



@Task_Routes.delete("/delete_task/{task_id}" , status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id:int , db:Session = Depends(get_db),user = Depends(is_authenticated)):

    return controller.delete_task(task_id,db , user)