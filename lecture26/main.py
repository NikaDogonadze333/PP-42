from typing import Optional

from fastapi import FastAPI, Query

from lecture26.schema import Priority, TaskCreateRequest, TaskStatus

app = FastAPI(
    title="Task Creation API",
    version="1.0.0",
    description="Task creation, Enum options, validation, and filtering API.",
)

tasks: list[dict] = []
next_task_id: int = 1


@app.get("/tasks/options")
async def get_task_options():
    return {
        "priorities": [member.value for member in Priority.__members__.values()],
        "statuses": [member.value for member in TaskStatus.__members__.values()],
    }


@app.post("/tasks", status_code=201)
async def create_task(data: TaskCreateRequest):
    global next_task_id
    created_task = {
        "id": next_task_id,
        **data.model_dump(),
    }
    next_task_id += 1
    tasks.append(created_task)
    return created_task


@app.get("/tasks")
async def get_tasks(
    priority: Optional[Priority] = Query(default=None),
    status: Optional[TaskStatus] = Query(default=None),
):
    filtered_tasks = tasks
    if priority is not None:
        filtered_tasks = [task for task in filtered_tasks if task["priority"] == priority]
    if status is not None:
        filtered_tasks = [task for task in filtered_tasks if task["status"] == status]
    return filtered_tasks