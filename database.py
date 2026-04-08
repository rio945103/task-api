import os
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import DeclarativeBase, Session
from datetime import datetime

engine = create_engine(os.environ.get("DATABASE_URL", "postgresql://postgres:YOKO23ryo@localhost:5432/worklog_db"))

class Base(DeclarativeBase):
    pass

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String, nullable=False)
    priority = Column(Integer, default=1)
    done = Column(Integer, default=0)
    created_at = Column(String, default=lambda: datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

def init_db():
    Base.metadata.create_all(engine)

def create_task(title: str, priority: int):
    with Session(engine) as session:
        task = Task(title=title, priority=priority)
        session.add(task)
        session.commit()

def get_all_tasks():
    with Session(engine) as session:
        tasks = session.query(Task).order_by(Task.id.desc()).all()
        return [
            {"id": t.id, "title": t.title, "priority": t.priority, "done": t.done, "created_at": t.created_at}
            for t in tasks
        ]

def complete_task(task_id: int):
    with Session(engine) as session:
        task = session.query(Task).filter(Task.id == task_id).first()
        if task:
            task.done = 1
            session.commit()
            return True
        return False

def delete_task(task_id: int):
    with Session(engine) as session:
        task = session.query(Task).filter(Task.id == task_id).first()
        if task:
            session.delete(task)
            session.commit()
            return True
        return False