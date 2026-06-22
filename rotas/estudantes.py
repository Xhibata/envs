from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from core.database import get_banco
from core.auth import obter_usuario_logado

from schema.estudante_schema import EstudanteCreate, EstudanteUpdate
from repositories.estudante_repository import EstudanteRepository
from services.estudante_service import EstudanteService

roteador = APIRouter(
    prefix="/estudantes",
    tags=["Estudantes"]
)

# PODE DAR XABU AQUI
# ROTA QUE CRIA ESTUDANTE
@roteador.post(
    "",
    #response_model=EstudanteResponse,
    status_code=201
)
def criar(
    estudante: EstudanteCreate,
    db: Session = Depends(get_banco),
    usuario=Depends(obter_usuario_logado)
):
    repository = EstudanteRepository(db)
    service = EstudanteService(repository)
    return service.criar_estudante(estudante)

# ROTA QUE LISTA TODOS ESTUDANTES
@roteador.get(
    "",
    #response_model=list[EstudanteResponse]
)
def listar(
    db: Session = Depends(get_banco)
):
    repository = EstudanteRepository(db)
    service = EstudanteService(repository)
    return service.listar_estudantes()

# ROTA QUE BUSCA ESTUDANTE
@roteador.get(
    "/{estudante_id}",
    #response_model=EstudanteResponse
)
def buscar(
    estudante_id: int,
    db: Session = Depends(get_banco)
):
    repository = EstudanteRepository(db)
    service = EstudanteService(repository)
    return service.buscar_estudante(estudante_id)

@roteador.put("/{estudante_id}")
def atualizar(
    estudante_id: int,
    estudante: EstudanteUpdate,
    db: Session = Depends(get_banco),
    usuario=Depends(obter_usuario_logado)
):
    repository = EstudanteRepository(db)
    service = EstudanteService(repository)
    return service.atualizar_estudante(estudante_id, estudante)
    
# ROTA QUE EXCLUÍ ESTUDANTE
@roteador.delete(
    "/{estudante_id}",
    #response_model=EstudanteResponse
)
def excluir(
    estudante_id: int,
    db: Session = Depends(get_banco),
    usuario=Depends(obter_usuario_logado)
):
    repository = EstudanteRepository(db)
    service = EstudanteService(repository)
    return service.excluir_estudante(estudante_id)