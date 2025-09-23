from fastapi import FastAPI, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
import json

app = FastAPI()
templates = Jinja2Templates(directory="templates")
DB_FILE = "database.json"


def read_db():
    with open(DB_FILE) as f:
        return json.load(f)


def write_db(data):
    with open(DB_FILE, "w") as f:
        json.dump(data, f)


@app.get("/")
async def homepage(request: Request):
    todos = read_db()
    return templates.TemplateResponse("todolist.html", {"request": request, "todos": todos})


@app.post("/add")
async def add_task(request: Request, newtask: str = Form(...)):
    todos = read_db()
    next_id = str(len(todos) + 1)
    todos[next_id] = newtask
    write_db(todos)
    return RedirectResponse("/", status_code=303)


@app.get("/delete/{task_id}")
async def delete_task(task_id: str):
    todos = read_db()
    if task_id in todos:
        del todos[task_id]
        write_db(todos)
    return RedirectResponse("/", status_code=303)


@app.get("/edit/{task_id}")
async def edit_page(request: Request, task_id: str):
    todos = read_db()
    return templates.TemplateResponse("edit.html", {"request": request, "task_id": task_id, "task": todos[task_id]})


@app.post("/edit/{task_id}")
async def edit_task(task_id: str, updated: str = Form(...)):
    todos = read_db()
    todos[task_id] = updated
    write_db(todos)
    return RedirectResponse("/", status_code=303)
