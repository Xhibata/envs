from sqlalchemy.orm import Session

from models.estudante import Estudante

class EstudanteRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, estudante: Estudante):
        # INSERT INTO estudantes VALUES ...
        self.db.add(estudante)
        self.db.commit()
        self.db.refresh(estudante)
        return estudante

    def get_all(self):
        # SELECT * FROM estudantes
        return self.db.query(Estudante).all()

    def get_by_id(self, estudante_id: int):
        # SELECT * FROM estudantes WHERE id = #id
        return (
            self.db.query(Estudante)
            .filter(Estudante.id == estudante_id)
            .first()
        )

    def get_by_email(self, email: str):
        # SELECT * FROM estudantes where email = teste@email.com
        return (
            self.db.query(Estudante)
            .filter(Estudante.email == email)
            .first()
        )

    def update(self, estudante):
        self.db.commit()
        self.db.refresh(estudante)
        return estudante

    def delete(self, estudante: Estudante):
        self.db.delete(estudante)
        self.db.commit()