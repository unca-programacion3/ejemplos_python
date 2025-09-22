class Rectangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def calcular_area(self):
        return self.base * self.altura


class Circulo:
    def __init__(self, radio):
        self.radio = radio

    def calcular_area(self):
        return 3.14 * self.radio ** 2


def obtener_area(figura):
    if hasattr(figura, 'calcular_area'):
        return figura.calcular_area()

    return 0


rectangulo = Rectangulo(4, 6)
circulo = Circulo(10)

print(f'Area del rectagulo: {obtener_area(rectangulo)}')
print(f'Area del circulo: {obtener_area(circulo)}')
