import os
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from db import get_db, engine , Base
from sqlalchemy import text
from router.device import router as DeviceRouter
from router.sensors import router as SensorRouter
from router.group import router as GroupRouter
from router.server import router as ServerRouter
from router.verify import router as VerifyRouter


Base.metadata.create_all(bind=engine)
app = FastAPI()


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
app.include_router(ServerRouter)
app.include_router(VerifyRouter)



@app.on_event('startup')
def create_dir():
    try:
        os.mkdir('store')
    except FileExistsError:
        pass
