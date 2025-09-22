class Vuelo:

    def __init__(self, capacidad):
        self.capacidad = capacidad
        self.pasajeros = []

    def add_pasajeros(self, nombre):
        if not self.asientos_disponibles():
            return False
        self.pasajeros.append(nombre)
        return True

    def asientos_disponibles(self):
        return self.capacidad - len(self.pasajeros)


vuelo = Vuelo(capacidad=3)

personas = ["Karina", "Mario", "Ruben", "Carla"]
for persona in personas:
    if vuelo.add_pasajeros(persona):
        print(f"Se agregó a {persona} al vuelo.")
    else:
        print(f"No hay asientos disponibles para {persona}.")
