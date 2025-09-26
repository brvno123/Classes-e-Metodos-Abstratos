from abc import ABC, abstractmethod

class Arquivo(ABC):
    def __init__(self, nome: str):
        self.nome = nome

    @abstractmethod
    def abrir(self):
        pass

class ArquivoTexto(Arquivo):
    def abrir(self):
        print(f"Abrindo arquivo de texto: {self.nome}.txt")

class ArquivoImagem(Arquivo):
    def abrir(self):
        print(f"Exibindo imagem: {self.nome}.png")

def main():
    texto = ArquivoTexto("documento")
    imagem = ArquivoImagem("foto")

    texto.abrir()
    imagem.abrir()

if __name__ == "__main__":
    main()
