from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
import sqlite3

app = FastAPI()
templates = Jinja2Templates(directory="./templates")

DB_PATH = "./students.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            phone TEXT NOT NULL,
            address TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

init_db()

@app.get("/", response_class=HTMLResponse)
async def form(request: Request):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT id, name, phone, address FROM students")
    students = c.fetchall()
    conn.close()
    return templates.TemplateResponse("form.html", {"request": request, "students": students})

@app.post("/add", response_class=HTMLResponse)
async def add_student(request: Request, id: str = Form(...), name: str = Form(...), phone: str = Form(...), address: str = Form(...)):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    try:
        c.execute("INSERT INTO students (id, name, phone, address) VALUES (?, ?, ?, ?)", (id, name, phone, address))
        conn.commit()
        msg = "Thêm sinh viên thành công!"
    except sqlite3.IntegrityError:
        msg = "Mã sinh viên đã tồn tại!"
    c.execute("SELECT id, name, phone, address FROM students")
    students = c.fetchall()
    conn.close()
    return templates.TemplateResponse("form.html", {"request": request, "msg": msg, "students": students})
