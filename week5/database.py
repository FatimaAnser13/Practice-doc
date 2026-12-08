
from sqlalchemy import create_engine, String, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker


# DATABASE SETUP
engine = create_engine("sqlite:///tasks.db")

SessionLocal = sessionmaker(bind=engine)


# BASE CLASS
class Base(DeclarativeBase):
    pass


# TASK MODEL
class Task(Base):
    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(120))
    status: Mapped[str] = mapped_column(
        String(20), default="todo"
    )


# CREATE DATABASE TABLE
Base.metadata.create_all(engine)



with SessionLocal() as db:

    # CREATE
    task = Task(title="Learn SQLAlchemy")

    db.add(task)
    db.commit()
    db.refresh(task)

    print("CREATE:")
    print(task.id, task.title, task.status)


    # READ
    todo = db.scalars(
        select(Task).where(Task.status == "todo")
    ).all()

    print("\nREAD:")
    for t in todo:
        print(t.id, t.title, t.status)

    one = db.get(Task, task.id)


    # UPDATE
    if one:
        one.status = "done"
        db.commit()

        print("\nUPDATE:")
        print(one.id, one.title, one.status)


    # DELETE
    if one:
        db.delete(one)
        db.commit()

        print("\nDELETE:")
        print("Task deleted successfully!")
