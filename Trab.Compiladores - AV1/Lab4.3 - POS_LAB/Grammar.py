from Consts import Consts
from Error import Error
from SemanticVisitor import *

class Grammar:
    def __init__(self, parser):
        self.parser = parser

    def Rule(self):
        return self.GetParserManager().fail(f"{Error.parserError}: Implementar!")

    def CurrentToken(self):
        return self.parser.CurrentTok()

    def NextToken(self):
        return self.parser.NextTok()

    def GetParserManager(self):
        return self.parser.Manager()

    @staticmethod
    def StartSymbol(parser):
        resultado = Historia(parser).Rule()
        curr = parser.CurrentTok()
        if curr is not None and curr.type != Consts.EOF: 
            return resultado.fail(f"{Error.parserError}: Esperado '.' ao final da historia")
        return resultado

class Historia(Grammar):
    def Rule(self):
        ast = self.GetParserManager()
        
        # Inicia a construção do nó da AST
        frases = []
        
        res_frase = Frase(self.parser).Rule()
        if res_frase.error: return res_frase
        frases.append(res_frase.node)
        
        while self.CurrentToken() is not None and \
              self.CurrentToken().value is not None and \
              self.CurrentToken().value.lower() in [Consts.E, Consts.DEPOIS]:
            
            self.NextToken() # Consome o conector
            res_comp = Frase(self.parser).Rule()
            if res_comp.error: return res_comp
            frases.append(res_comp.node)
            
        # Retorna a estrutura para o Parser exibir (ajuste conforme a AST do seu professor)
        return ast.success({'type': 'Historia', 'conteudo': frases})

class Frase(Grammar):
    def Rule(self):
        ast = self.GetParserManager()
        
        # 1. Artigo Inicial
        tok = self.CurrentToken()
        if tok is None or tok.value.upper() != "O":
            return ast.fail(f"{Error.parserError}: A frase deve começar com 'O'.")
        self.NextToken()
        
        # 2. Personagem
        tok = self.CurrentToken()
        personagens_validos = [Consts.GATO, Consts.MENINO, Consts.DRAGAO, Consts.CAVALEIRO]
        if tok is None or tok.value.lower() not in personagens_validos:
            return ast.fail(f"{Error.parserError}: Esperado um Personagem ('gato', 'menino', 'dragao' ou '0')")
        p_val = tok.value
        self.NextToken()
        
        # 3. Verbo (Ação)
        tok = self.CurrentToken()
        acoes_validas = [Consts.COMEU, Consts.ACHOU, Consts.DERRUBOU, Consts.SEGUROU]
        if tok is None or tok.value.lower() not in acoes_validas:
            return ast.fail(f"{Error.parserError}: Esperado uma Acao ('comeu', 'achou' ou 'derrubou')")
        a_val = tok.value
        self.NextToken()
        
        # 4. Artigo 'o'
        tok = self.CurrentToken()
        if tok is None or tok.value.lower() != "o":
            return ast.fail(f"{Error.parserError}: Esperado artigo 'o' antes do objeto.")
        self.NextToken()
        
        # 5. Objeto
        tok = self.CurrentToken()
        objetos_validos = [Consts.PAO, Consts.LIVRO, Consts.CASTELO, Consts.ESPADA]
        if tok is None or tok.value.lower() not in objetos_validos:
            return ast.fail(f"{Error.parserError}: Esperado um Objeto ('pao', 'livro' ou 'castelo')")
        o_val = tok.value
        self.NextToken()
        
        # 6. Complemento (Opcional)
        Complemento(self.parser).Rule()

        # 7. Ponto Final
        tok = self.CurrentToken()
        if tok is not None and tok.type == Consts.PONTO:
            self.NextToken()
        
        # Criando o dicionário da AST para o print do Parser
        no_frase = {
            'type': 'Frase',
            'personagem': {'type': 'Personagem', 'value': p_val},
            'acao': {'type': 'Acao', 'value': a_val},
            'objeto': {'type': 'Objeto', 'value': o_val}
        }
        return ast.success(no_frase)

class Complemento(Grammar):
    def Rule(self):
        ast = self.GetParserManager()
        tok = self.CurrentToken()
        if tok is not None and tok.value is not None:
            if tok.value.lower() in [Consts.RAPIDAMENTE, Consts.LENTAMENTE, Consts.SILENCIOSAMENTE]:
                self.NextToken()
        return ast.success(None)