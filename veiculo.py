from abc import ABC, abstractmethod

class Veiculo(ABC):
    def __init__(self, marca: str, modelo: str):
        self.marca = marca
        self.modelo = modelo
        self.velocidade = 0  # Velocidade inicial

    @abstractmethod
    def acelerar(self):
        pass

    @abstractmethod
    def frear(self):
        pass

    def __str__(self):
        return f"{self.marca} {self.modelo} - Velocidade: {self.velocidade} km/h"

class Carro(Veiculo):
    def acelerar(self):
        self.velocidade += 10
        print(f"O carro acelerou para {self.velocidade} km/h")

    def frear(self):
        self.velocidade = max(0, self.velocidade - 10)
        print(f"O carro reduziu para {self.velocidade} km/h")

class Moto(Veiculo):
    def acelerar(self):
        self.velocidade += 15
        print(f"A moto acelerou para {self.velocidade} km/h")

    def frear(self):
        self.velocidade = max(0, self.velocidade - 15)
        print(f"A moto reduziu para {self.velocidade} km/h")

def main():
    carro = Carro("Toyota", "Corolla")
    moto = Moto("Honda", "CB 500")

    print(carro)
    carro.acelerar()
    carro.acelerar()
    carro.frear()
    print(carro)

    print()

    print(moto)
    moto.acelerar()
    moto.frear()
    print(moto)

if __name__ == "__main__":
    main()
