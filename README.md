# FastAPI Todo List App

This is a simple **Todo List Application** built with [FastAPI](https://fastapi.tiangolo.com/).  
It demonstrates the basics of building an API with FastAPI, using Jinja2 templates for rendering, and JSON file storage for persistence.

## Features
- Add new tasks
- Edit existing tasks
- Delete tasks
- Data stored in a local JSON file
- Simple UI built with Bootstrap

## Project Structure
```

TODO/
│── main.py              # FastAPI application
│── database.json        # Stores the todo list
│── requirements.txt     # Project dependencies
│── templates/
│    ├── todolist.html   # Main UI
│    └── edit.html       # Edit page

```

## Installation

1. Clone the repository:
    ```bash
    git clone https://github.com/medha-scaler/todo-app.git
    cd todo-app
    ```

2. Create and activate a virtual environment

    For Windows users:

    ```bash
    pip install virtualenv
    ```

    For Linux users:

    ```bash
    sudo pip install virtualenv
    ```

    Then, for Windows users:

    ```bash
    mkdir TODO
    cd TODO
    virtualenv venv
    venv\Scripts\activate
    ```

    For Linux / MacOS users:

    ```bash
    mkdir TODO
    cd TODO
    virtualenv venv
    source venv/bin/activate
    ```


3. Install dependencies:

    ```bash
    pip install -r requirements.txt
    ```

## Running the Application

Run the server with:

```bash
uvicorn main:app --reload
```

Then open your browser and go to:

```
http://127.0.0.1:8000/
```

## Example Todos

`database.json` comes preloaded with some sample tasks:

```json
{
  "1": "Finish FastAPI assignment",
  "2": "Learn SQL basics",
  "3": "Push project to GitHub"
}
```



