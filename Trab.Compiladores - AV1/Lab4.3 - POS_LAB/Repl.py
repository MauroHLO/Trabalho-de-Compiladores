from Lexer import Lexer
from cmd import Cmd
from Parser import Parser

class Repl(Cmd):
    prompt = 'UFC> '

    def do_exit(self, inp):
        return True

    def help_exit(self):
        print('Digite\n :q para sair\n :s para ver a gramática!')
        return False

    def emptyline(self): 
        pass

    def do_s(self, arg=None):
        print("\nGRAMATICA:")
        print('<Historia>    ::= "O" <Personagem> " " <Acao> " o " <Objeto> "."')
        print('<Personagem>  ::= "gato" | "menino" | "dragao" | "cavaleiro"')
        print('<Acao>        ::= "comeu" | "achou" | "derrubou" | "segurou"')
        print('<Objeto>      ::= "pao" | "livro" | "castelo" | "espada"')
        print('\nEXEMPLO: O menino achou o livro.')
        return False

    def default(self, inp):
        if inp == ':q':
            return self.do_exit(inp)
        elif inp == ':h':
            return self.help_exit()
        elif inp == ':s':
            return self.do_s()
        
        self.analisador(inp)
        return False

    do_EOF = do_exit
    help_EOF = help_exit

    def run(self, linha):
        lexer = Lexer(linha)
        tokens, error = lexer.makeTokens()
        if error:
            return tokens, None, error
        
        astInfo = Parser.instance().Parsing(tokens)
        if astInfo.error:
            return tokens, None, astInfo.error
        
        return tokens, astInfo.node, None

    def analisador(self, linha):
        linha = linha.strip()
        if not linha: return

        tokens, ast_root, error = self.run(linha)
        
        # Exibe o Lexer (sempre, como na imagem)
        if tokens:
            print(f"Lexer: {tokens}")
        
        if error:
            # Exibe o erro entre parênteses conforme imagem
            print(f'Log de Erro: ({error})')
        else: 
            # Exibe a árvore da frase (Parser)
            print(f'Parser: {ast_root}')

if __name__ == '__main__':
    Repl().cmdloop()