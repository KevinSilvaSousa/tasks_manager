from sqlalchemy import Integer, String, ForeignKey, CheckConstraint, Boolean
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import DateTime, func
from src.models.statusmanager import StatusManager

from datetime import datetime, timezone
import enum

from sqlalchemy import Enum as SQLAlchemyEnum

# declarative base class: 
# Ela serve como classe base para você definir as tabelas do BD como classes Python, conectando seus modelos de dados às tabelas reais e centralizando os metadados do esquema.
class Database(DeclarativeBase):
    pass



class Task(Database):
    __tablename__ = "tasks"

    task_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    task: Mapped[str] = mapped_column(String, nullable=False)
    # native_enum=False: utiliza uma coluna textual, em vez do tipo Enum nativo do PostgreSQL.
    #create_constraint=True: solicita a criação de uma restrição CHECK para limitar os valores.
    #values_callable: determina que o SQLAlchemy utilize os valores .value da enumeração.
    status: Mapped[StatusManager] = mapped_column(SQLAlchemyEnum
    (StatusManager, name="task_status", native_enum=False,
        create_constraint=True,
        values_callable=lambda enum_cls: [
            item.value for item in enum_cls
        ],
    ),
    nullable=False
)
    creation_date: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)


    #É utilizado para dar configs adicionais da tabela
    __table_args__ = (
        #Serve para estabelecer restrições diretamente do bd
        CheckConstraint(
            "length(trim(task)) > 0",
            name="ck_tasks_task_not_blank",
        ),
    )


#ID gerado pelo banco.
#Descrição obrigatória.
#Status limitado aos quatro valores permitidos.
#Data de criação gerada automaticamente.