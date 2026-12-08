from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column
from database import Base


class Employee(Base):

    __tablename__ = "employees"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    department: Mapped[str] = mapped_column(String(50))
    salary: Mapped[int]

    status: Mapped[str] = mapped_column(
        String(20),
        default="Active"
    )