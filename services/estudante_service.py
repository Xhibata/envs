from fastapi import HTTPException

from models import estudante
from models.estudante import Estudante
from repositories.estudante_repository import EstudanteRepository

class EstudanteService:
    def __init__(self, repository: EstudanteRepository):
        self.repository = repository

    def criar_estudante(self, dados):
        estudante_existe = self.repository.get_by_email(
            dados.email
        )

        if estudante_existe:
            raise HTTPException(
                status_code=400,
                detail="Email já cadastrado"
            )

        estudante = Estudante(
            nome=dados.nome,
            email=dados.email,
            idade=dados.idade
        )

        estudante = self.repository.create(estudante)
        
        return {
            "Mensagem": "Estudante criado com sucesso",
            "objeto": estudante
        }

    def listar_estudantes(self):
        lista = self.repository.get_all()
        return {
            "total de alunos": len(lista),
            "objetos": lista
        }

    def buscar_estudante(self, estudante_id: int):
        estudante = self.repository.get_by_id(
            estudante_id
        )

        if not estudante:
            raise HTTPException(
                status_code=404,
                detail="Estudante não encontrado"
            )

        return {
            "mensagem": "Estudante encontrado",
            "objeto": estudante
        }

    def atualizar_estudante(self, estudante_id: int, dados):
        estudante = self.repository.get_by_id(
            estudante_id
        )

        if not estudante:
            raise HTTPException(
                status_code=404,
                detail="Estudante não encontrado"
            )

        email_existente = self.repository.get_by_email(
            dados.email
        )
        
        if email_existente and email_existente.id != estudante_id:
            raise HTTPException(
                status_code=400,
                detail="Email já cadastrado"
            )
            
        estudante.nome = dados.nome
        estudante.email = dados.email
        estudante.idade = dados.idade
        
        estudante = self.repository.update(estudante)
        
        return {
            "mensagem": "Estudante atualizado com sucesso",
            "objeto": estudante
        }
        
    def excluir_estudante(self, estudante_id: int):
        # 'resultado' recebe o dicionário retornado pelo buscar_estudante
        resultado = self.buscar_estudante(estudante_id)
    
        # Extrai o objeto real do modelo SQLAlchemy de dentro do dicionário
        estudante_objeto = resultado["objeto"]
    
        # Passa o objeto mapeado para o repositório deletar
        self.repository.delete(estudante_objeto)
        
        return {
        "mensagem": "Estudante excluido com sucesso",
        "objeto": resultado["objeto"]
    }

