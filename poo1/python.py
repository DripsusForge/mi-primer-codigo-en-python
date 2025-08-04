class Coche:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo
        self.encendido = True

    def encender(self):
        self.encendido = True

    def apagar(self):
        self.encendido = False

    def estado(self):
        if self.encendido:
            print(f"El coche {self.marca} {self.modelo} está encendido")
        else:
            print(f"El coche {self.marca} {self.modelo} está apagado")


if __name__ == "__main__":
    mi_coche = Coche("Chevrolet", "Spark")
    mi_coche.estado()
    mi_coche.apagar()
    mi_coche.estado()


