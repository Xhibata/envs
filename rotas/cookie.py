from fastapi import Cookie, Response

@roteador.get("/tema/{tema}")
def definir_tema(
    tema: str,
    response: Response
):
    response.set_cookie(
        key="tema",
        value=tema,
        max_age=3600,
    )
    
    return {
        "message": "tema salvo",
        "tema": tema
    }
    
@roteador.get("/tema")
def obter_tema(tema: str = Cookie(default="claro")):
    return {"tema": tema}