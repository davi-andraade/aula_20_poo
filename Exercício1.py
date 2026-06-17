class Carro:
    def __init__(self, marcaDigitada, modeloDigitado, velocidadeDigitada):
        self.marca = marcaDigitada
        self.modelo = modeloDigitado
        self.velocidade = velocidadeDigitada

    def apresentar(self):
        print(f'Marca: {self.marca} | Idade: {self.modelo} | Velocidade: {self.velocidade}')

    def acelerar(self):
        self.velocidade += 10

    def frear(self):
        self.velocidade = 0

    def exibirVelocidade(self):
        print(f'Velocidade atual {self.velocidade} km/h')

carro1 = Carro(f'Volkswagen', 'Gol', 100)
carro1.apresentar()
carro1.exibirVelocidade()
carro1.acelerar()
carro1.exibirVelocidade()
carro1.frear()
carro1.exibirVelocidade()