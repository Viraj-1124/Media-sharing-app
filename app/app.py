from fastapi import FastAPI, HTTPException
from app.schemas import PostCreate
from app.db import posts, create_db_and_tables, get_async_session
from sqlalchemy.ext.asyncio import AsyncSession
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)

text_posts = {
    1: {
        "title": "New post",
        "content": "Cool test post"
    },
    2: {
        "title": "Backend Project Update",
        "content": "Implemented JWT authentication and protected routes."
    },
    3: {
        "title": "Learning FastAPI",
        "content": "FastAPI is fast, simple, and great for building REST APIs."
    },
    4: {
        "title": "Interview Prep",
        "content": "Practiced CRUD APIs, error handling, and database relations."
    },
    5: {
        "title": "Data Analytics",
        "content": "Exploring Pandas for data cleaning and visualization."
    }
}

@app.get("/posts")
def get_posts(limit: int = None):
    if limit:
        return list(text_posts.values())[:limit]
    return text_posts

@app.get("/posts/{id}")
def get_by_id(id: int):
    if id not in text_posts:
        raise HTTPException(status_code=404, detail="post not found")
    return text_posts.get(id)


@app.post("/posts")
def create_post(post: PostCreate):
    new_post = {"title": post.title, "content":post.content}
    text_posts[max(text_posts.keys())+1] = new_post
    return new_post