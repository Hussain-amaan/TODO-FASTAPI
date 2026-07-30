from fastapi import FastAPI
from src.utils.db import Base,engine
from src.tasks.models import TaskModel


Base.metadata.create_all(engine)

App=FastAPI(title="TODO APPLICATION")