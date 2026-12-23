from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field

from app import database


@asynccontextmanager
async def lifespan(app: FastAPI):
    database.init_db()
    yield


app = FastAPI(lifespan=lifespan)


class NewTask(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    title: str = Field(min_length=1, max_length=200)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/tasks", status_code=201)
def create_task(task: NewTask):
    return database.add_task(task.title)


@app.get("/tasks")
def get_tasks():
    return database.list_tasks()


class TaskUpdate(BaseModel):
    done: bool = Field(strict=True)


@app.patch("/tasks/{task_id}")
def update_task(task_id: int, changes: TaskUpdate):
    task = database.update_task(task_id, changes.done)

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task


@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int):
    if not database.delete_task(task_id):
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )
