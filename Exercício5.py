class Celular:
    def __init__(self, marcaDigitada, modeloDigitado, bateriaDigitada):
        self.marca = marcaDigitada
        self.modelo = modeloDigitado
        self.bateria = bateriaDigitada

    def ligar(self):
        self.bateria = self.bateria - 10

        if self.bateria < 0:
            self.bateria = 0

        print("Bateria:", self.bateria, "%")

    def carregar(self):
        self.bateria = self.bateria + 10

        if self.bateria > 100:
            self.bateria = 100

        print("Bateria:", self.bateria, "%")


marca = input("Digite a marca: ")
modelo = input("Digite o modelo: ")
bateria = int(input("Digite a bateria: "))

celular1 = Celular(marca, modelo, bateria)

celular1.ligar()
celular1.carregar()