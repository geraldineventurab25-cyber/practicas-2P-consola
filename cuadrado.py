class cuadrado:
    def __init__(self, lado):
        self.lado = lado

    def calcular_area(self):
        area = self.lado * self.lado
        return area

    def calcular_perimetro(self):
        return 4 * self.lado
        