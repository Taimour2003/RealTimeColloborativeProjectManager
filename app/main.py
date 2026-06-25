from fastapi import FastAPI,Query,Path,HTTPException
from fastApiProjectManager.app.schemas import TaskCreate, TaskResponse, TaskStatus
from typing import Optional

app = FastAPI(title="Project Manager API",version="1.0")

tasksDb = []
idCounter = 1

@app.post("/tasks",response_model=TaskResponse,status_code=201)
def create_task(task:TaskCreate):
    global idCounter

    newtask=task.model_dump()
    newtask["id"]=idCounter
    
    tasksDb.append(newtask)
    idCounter+=1
    
    return newtask

@app.get("/tasks",response_model=list[TaskResponse])
def get_tasks(status:Optional[TaskStatus]=Query(None,description="Filter tasks by status")):
    if status:
        filtered_tasks = [task for task in tasksDb if task["status"] == status]
        return filtered_tasks
    return tasksDb

    
    
@app.get("/tasks/{task_id}",response_model=TaskResponse)
def get_task(task_id:int=Path(...,description="ID of the task to retrieve")):
    for task in tasksDb:
        if task["id"]==task_id:
            return task

    raise HTTPException(status_code=404,detail=F"Task with id {task_id} not found")

@app.put("/tasks/{task_id}",response_model=TaskResponse)
def update_task(task_id:int,updated_task:TaskCreate):
    for index,task in enumerate(tasksDb):
        if task["id"]==task_id:
            tasksDb[index].update(updated_task.model_dump())
            return tasksDb[index]
    
    raise HTTPException(status_code=404,detail=F"Task with id {task_id} not found")

@app.delete("/tasks/{task_id}",status_code=204)
def delete_task(task_id:int):
    global tasksDb
    for index,task in enumerate(tasksDb):
        if task["id"]==task_id:
            del tasksDb[index]
            return
    raise HTTPException(status_code=404,detail=F"Task with id {task_id} not found")



from fastapi import FastAPI, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.api.deps import get_db, get_current_user

app = FastAPI()

@app.get("/projects")
async def get_projects(
    db: AsyncSession = Depends(get_db), 
    current_user: str = Depends(get_current_user)
):
    # Yeh endpoint tabhi chalega agar valid JWT token diya jaye ga
    # Aur isme async database queries run ho sakti hain
    return {"message": f"Hello {current_user}, here are your projects!"}