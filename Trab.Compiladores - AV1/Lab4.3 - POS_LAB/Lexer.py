from Consts import Consts
from Token import Token
from Error import Error

class Lexer:
    def __init__(self, source_code):
        self.code = source_code
        self.current = None
        self.indice, self.coluna, self.linha = -1, -1, 0
        self.__advance()

    def __advance(self):
        self.__advanceCalc(self.current)
        self.current = self.code[self.indice] if self.indice < len(self.code) else None

    def __advanceCalc(self, _char=None):
        self.indice += 1
        self.coluna += 1
        if _char == '\n':
                self.linha += 1
                self.coluna = 0
        return self

    def makeTokens(self):
        tokens = []
        while self.current != None:
            if self.current in ' \t\r\n':
                self.__advance()
            elif self.current == '.':
                tokens.append(Token(Consts.PONTO))
                self.__advance()
            elif self.current in Consts.LETRAS:
                tokens.append(self.__makeId())
            else:
                char = self.current
                self.__advance()
                return [], Error(f"{Error.lexerError}: Caractere ilegal '{char}'")

        tokens.append(Token(Consts.EOF))
        return tokens, None

    def __makeId(self):
        lexema = ''
        while self.current != None and (self.current in Consts.LETRAS_DIGITOS or self.current == '_'):
            lexema += self.current
            self.__advance()

        # Verifica se o lexema é uma palavra reservada ou apenas um ID comum
        if lexema in Consts.KEYS:
            return Token(Consts.KEY, lexema)
        return Token(Consts.ID, lexema)