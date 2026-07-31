from fastapi import APIRouter,Depends
from src.tasks import controller
from src.tasks.dtos import TaskSchema
from src.utils.db import get_db

Task_Routes=APIRouter(prefix="/tasks")


@Task_Routes.post("/create")
def create_task(body:TaskSchema,db = Depends(get_db)):
    return controller.create_task(body,db)


@Task_Routes.get("/all_taks")
def get_all_task(db = Depends(get_db)):
    return controller.get_tasks(db)


@Task_Routes.get("/one_task/{task_id}")
def get_one_task(task_id: int , db=Depends(get_db)):

    return controller.get_one_task(task_id,db)


@Task_Routes.put("/update_task/{task_id}")
def update_task(body: TaskSchema , task_id:int , db=Depends(get_db)):
    return controller.update_task(body , task_id , db )

@Task_Routes.delete("/delete_task/{task_id}")
def delete_task(task_id:int , db=Depends(get_db)):
    return controller.delete_task(task_id,db)