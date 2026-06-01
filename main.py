from fastapi import FastAPI
from SRC.utils.db import Base,engine
from SRC.tasks.models import TaskModel
from SRC.tasks.router import task_routes

Base.metadata.create_all(engine)


app=FastAPI(tittle= "task managemnent system ")

app.include_router(task_routes)
