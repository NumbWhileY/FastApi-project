from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.v1.routers import router
from database.db import create_tables
import asyncio

app =  FastAPI()
app.add_middleware(CORSMiddleware, 
                   allow_origins=["*"], 
                   allow_methods=["*"])

app.include_router(router)


if __name__ == "__main__":
    asyncio.run(create_tables())
    import uvicorn
    uvicorn.run('main:app', 
                host='127.0.0.1',
                port=8000,
                reload=True, 
                log_level='info')