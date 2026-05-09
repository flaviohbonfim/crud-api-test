import uvicorn
from fastapi import FastAPI
from api.routers.users import router as user_router
from core.database import engine
from models.user import Base

app = FastAPI(title="User CRUD API")

app.include_router(user_router)

@app.on_event("startup")
async def startup():
    # Create tables on startup for SQLite simplicity
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
