from routers import router as user
from fastapi import FastAPI
import uvicorn
from database import init_db
from contextlib import asynccontextmanager
@asynccontextmanager
async def lifespan(app:FastAPI):
    await init_db()
    yield
app=FastAPI(lifespan=lifespan)
app.include_router(user)
if __name__=="__main__":
    uvicorn.run("main:app",reload=True)