from abc import ABC, abstractmethod

class Funcionario(ABC):
    def __init__(self, nome: str, salario: float):
        self.nome = nome
        self.salario = salario

    @abstractmethod
    def calcular_bonus(self) -> float:
        pass

class Gerente(Funcionario):
    def calcular_bonus(self) -> float:
        return self.salario * 0.20  # 20% de bônus

class Desenvolvedor(Funcionario):
    def calcular_bonus(self) -> float:
        return self.salario * 0.10  # 10% de bônus

def main():
    gerente = Gerente("Ana", 10000.00)
    desenvolvedor = Desenvolvedor("Carlos", 8000.00)

    print(f"Bônus do gerente {gerente.nome}: R$ {gerente.calcular_bonus():.2f}")
    print(f"Bônus do desenvolvedor {desenvolvedor.nome}: R$ {desenvolvedor.calcular_bonus():.2f}")

if __name__ == "__main__":
    main()

