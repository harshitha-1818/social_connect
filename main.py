from fastapi import FastAPI
from app.routers import auth, users, posts, vote

app = FastAPI(title="Social Connect API")

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(posts.router)
app.include_router(vote.router)
