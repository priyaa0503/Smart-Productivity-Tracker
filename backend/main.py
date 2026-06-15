from fastapi import FastAPI
from sqlalchemy import create_engine, text
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DATABASE_URL = "mysql+pymysql://root:290515%40splVR@localhost/productivity_tracker"
engine = create_engine(DATABASE_URL)

@app.get("/")
def home():
    return {"message": "Productivity Tracker API"}

@app.get("/tasks")
def get_tasks():
    with engine.connect() as conn:
        result = conn.execute(text("SELECT * FROM tasks"))
        rows = result.fetchall()

    return [
        {
            "id": row[0],
            "task_name": row[1],
            "status": row[2]
        }
        for row in rows
    ]

@app.post("/tasks/{task_name}")
def add_task(task_name: str):
    try:
        with engine.connect() as conn:
            conn.execute(
                text(
                    "INSERT INTO tasks (task_name, status) VALUES (:task, 'Pending')"
                ),
                {"task": task_name}
            )
            conn.commit()

        return {"message": "Task Added"}

    except Exception as e:
        return {"error": str(e)}
@app.put("/tasks/{task_id}")
def complete_task(task_id: int):
    with engine.connect() as conn:
        conn.execute(
            text("UPDATE tasks SET status='Completed' WHERE id=:id"),
            {"id": task_id}
        )
        conn.commit()

    return {"message": "Task Completed"}

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    with engine.connect() as conn:
        conn.execute(
            text("DELETE FROM tasks WHERE id=:id"),
            {"id": task_id}
        )
        conn.commit()

    return {"message": "Task Deleted"}