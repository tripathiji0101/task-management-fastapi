from fastapi import APIRouter,Depends,status
from SRC.tasks  import controller
from SRC.tasks.dtos import taskschema,Taskresponseschema
from SRC.utils.db import get_db

task_routes=APIRouter(prefix="/task")



@task_routes.post("/create", response_model=Taskresponseschema,status_code=status.HTTP_201_CREATED)
def create_task(body:taskschema,db=Depends(get_db)):
    return controller.create_task(body,db)

@task_routes.get("/getall",status_code=status.HTTP_200_OK)
def get_all_tasks(db=Depends(get_db)):
    return controller.get_tasks(db)

@task_routes.get("/one_task/{task_id}",status_code=status.HTTP_200_OK)
def get_one_task(task_id:int ,db=Depends(get_db)):
    return controller.get_one_task(task_id,db)


@task_routes.put("/update_task/{task_id}",status_code=status.HTTP_200_OK)
def update_task(body:taskschema, task_id:int ,db=Depends(get_db)):
    return controller.update_task(body,task_id,db)

@task_routes.delete("/delete_task/{task_id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id:int ,db=Depends(get_db)):
    return controller.delete_task(task_id , db)