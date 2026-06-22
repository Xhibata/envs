from pydantic import BaseModel, EmailStr

# Request
class EstudanteCreate(BaseModel):
    nome: str
    email: EmailStr
    idade: int

class EstudanteUpdate(BaseModel):
    nome: str
    email: EmailStr
    idade: int

# Resposta
class EstudanteResponse(BaseModel):
    id: int
    nome: str
    email: EmailStr
    idade: int

    class Config:
        from_attributes = True