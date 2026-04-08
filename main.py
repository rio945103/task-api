from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from database import init_db, create_task, get_all_tasks, complete_task, delete_task

app = FastAPI()
init_db()

class TaskRequest(BaseModel):
    title: str
    priority: int = 1

@app.get("/tasks")
def read_tasks():
    return get_all_tasks()

@app.post("/tasks")
def add_task(request: TaskRequest):
    create_task(request.title, request.priority)
    return {"message": "タスクを追加しました", "title": request.title, "priority": request.priority}

@app.put("/tasks/{task_id}/complete")
def done_task(task_id: int):
    result = complete_task(task_id)
    if not result:
        raise HTTPException(status_code=404, detail="タスクが見つかりません")
    return {"message": "タスクを完了しました", "task_id": task_id}

@app.delete("/tasks/{task_id}")
def remove_task(task_id: int):
    result = delete_task(task_id)
    if not result:
        raise HTTPException(status_code=404, detail="タスクが見つかりません")
    return {"message": "タスクを削除しました", "task_id": task_id}