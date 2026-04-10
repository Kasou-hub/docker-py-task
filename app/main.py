from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

tasks = []

class Task(BaseModel):
    title: str

@app.get("/")
def home():
    return {"message": "Hello from FastAPI"}

@app.get("/tasks")
def get_tasks():
    return tasks

@app.post("/tasks")
def create_task(task: Task):
    tasks.append({"title": task.title})
    return {"message": "Task added", "task": task}