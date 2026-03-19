class HolaMundo:
    
    def __init__(self, mensaje: str):
        self.mensaje = mensaje

    def __str__(self) -> str:
        return self.mensaje


