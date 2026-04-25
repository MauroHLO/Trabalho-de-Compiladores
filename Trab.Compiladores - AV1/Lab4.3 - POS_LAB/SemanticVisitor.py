from TValue import *

class NoFrase:
    def __init__(self, conteudo):
        self.conteudo = conteudo

    def __repr__(self):
        return f'[Frase: {self.conteudo}]'

    def eval(self):
        # Apenas retorna o texto para o REPL mostrar
        return self.conteudo

class NoHistoria:
    def __init__(self, frases):
        self.frases = frases

    def __repr__(self):
        return f'História: {self.frases}'

    def eval(self):
        return "História validada com sucesso!"

# Removidos os nós de NoOpBinaria, NoNumber, etc., pois não são usados na StoryLang+