from contextlib import asynccontextmanager
from fastapi import FastAPI
from database import engine
from routers import router
from models import Base
import uvicorn
from fastapi.middleware.cors import CORSMiddleware


@asynccontextmanager
async def lifespan(app: FastAPI):
    #if alembic u dont need
    #async with engine.begin() as conn:
        #await conn.run_sync(Base.metadata.create_all)
    yield

app = FastAPI(lifespan=lifespan)
app.include_router(router)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8000", "http://127.0.0.1:8000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
if __name__=="__main__":
    uvicorn.run("main:app",reload=True,port=8000)
