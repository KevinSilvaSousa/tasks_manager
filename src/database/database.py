from sqlalchemy import Integer, String, ForeignKey, CheckConstraint, Boolean
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import DateTime, func
from src.models.statusmanager import StatusManager

from datetime import datetime, timezone



# declarative base class: 
# Ela serve como classe base para você definir as tabelas do BD como classes Python, conectando seus modelos de dados às tabelas reais e centralizando os metadados do esquema.
class Database(DeclarativeBase):
    pass



status_value = [f"'{status.value}'" for status in StatusManager]
status_sql = ", ".join(status_value)


class Task(Database):
    __tablename__ = "tasks"

    task_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    task: Mapped[str] = mapped_column(String, nullable=False)
    completed: Mapped[str] = mapped_column(String, nullable=False)
    creation_date: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    __table_args__ = (

        CheckConstraint(
            f"completed IN ({status_sql})",
            name="ck_tasks_completed_valid_values",
        ),
        CheckConstraint(
            "length(trim(task)) > 0",
            name="ck_tasks_task_not_blank",
        ),
    )


#ID gerado pelo banco.
#Descrição obrigatória.
#Status limitado aos quatro valores permitidos.
#Data de criação gerada automaticamente.