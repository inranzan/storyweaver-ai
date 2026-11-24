from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from core.config import settings


app = FastAPI(
    title="Storyweaver - Your choise, leads the game ending.",
    description="Take the game to an end with your choice.",
    version="1.0",
    docs_url="/docs"
)

app.add_middleware(
    CORSMiddleware, 
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True, 
    allow_methods=["*"], 
    allow_headers=["*"]
)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

# @app.get("/")
# async def root():
#     return {"message": "Hi, FastAPI is working."}