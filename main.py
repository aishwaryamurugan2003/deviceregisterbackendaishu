import os
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from db import get_db, engine , Base
from sqlalchemy import text
# import config
# import models
from router.device import router as DeviceRouter
from router.sensors import router as SensorRouter
from router.group import router as GroupRouter

# from router.script_router import script_router
# from router.version_router import version_router
# from router.token_router import token_router

Base.metadata.create_all(bind=engine)
app = FastAPI()

# def execute_sql_file(file_path):
#     with open(file_path, "r") as file:
#         sql_commands = file.read()
#         engine.execute(text(sql_commands))

# # Run SQL file at initialization
# execute_sql_file(os.path.join(os.path.dirname(__file__), "init.sql"))

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"status": "working fine :)"}


app.include_router(DeviceRouter)
app.include_router(SensorRouter)
app.include_router(GroupRouter)
# app.include_router(script_router)
# app.include_router(version_router)
# app.include_router(token_router)


@app.on_event('startup')
def create_dir():
    try:
        os.mkdir('store')
    except FileExistsError:
        pass
