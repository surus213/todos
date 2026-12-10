from fastapi import FastAPI, status, HTTPException
from database.db_connection import engine
from database.orm import Base
from models import Todo
from sqlalchemy import select
from database.db_connection import engine, SessionFactory
from schema import TodoResponse

Base.metadata.create_all(bind=engine)

app = FastAPI()

# 할 일 저장
todos = [
    {"id": 1, "title":"FastAPI 공부하기", "is_done":False},
    {"id": 2, "title":"운동하기", "is_done":True},
    {"id": 3, "title":"책 읽기", "is_done":False},    
]

# 전체 할 일 조회
@app.get(
        "/todos",
        response_model=list[TodoResponse],
        status_code=status.HTTP_200_OK,
)
def get_todos_handler():
    return todos

@app.get(
    "/todos",
    response_model=list[TodoResponse],
    status_code=status.HTTP_200_OK,
)
def get_todos_handler():
    session = SessionFactory()
    try:
        stmt = select(Todo)
        todos = session.execute(stmt).scalars().all()
        return todos
    finally:
        session.close()