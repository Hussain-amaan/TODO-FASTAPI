from fastapi import FastAPI
from src.utils.db import Base,engine
from src.tasks.router import Task_Routes
from src.users.router import user_routes

Base.metadata.create_all(engine)

App=FastAPI(title="TODO APPLICATION")
App.include_router(Task_Routes)
App.include_router(user_routes)