from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func

from core.database import Base

class Estudante(Base):
    # CREATE TABLE estudantes
    __tablename__ = "estudantes"

    # id SERIAL PRIMARY KEY
    id = Column(Integer, primary_key=True, index=True)
    # nome VARCHAR(100)
    nome = Column(String(150), nullable=False)
    # email VARCHAR(100)
    email = Column(String(255), nullable=False, unique=True)
    # idade INTEGER
    idade = Column(Integer, nullable=False)

    criado_em = Column(DateTime, server_default=func.now())