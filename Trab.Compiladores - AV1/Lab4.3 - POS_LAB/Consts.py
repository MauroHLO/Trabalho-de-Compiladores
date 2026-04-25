import string

class Consts:
    LETRAS = string.ascii_letters + "áéíóúãõç"
    LETRAS_DIGITOS = LETRAS
    UNDER = '_'
    
    # Tipos de Tokens Técnicos
    ID        = 'ID'
    KEY       = 'KEY'    # <--- ADICIONADO PARA RESOLVER O ERRO
    PONTO     = 'PONTO'
    EOF       = '$EOF'
    
    # Palavras Reservadas da Linguagem
    GATO      = 'gato'
    MENINO    = 'menino'
    DRAGAO    = 'dragao'
    CAVALEIRO = 'cavaleiro'
    COMEU     = 'comeu'
    ACHOU     = 'achou'
    DERRUBOU  = 'derrubou'
    SEGUROU   = 'segurou'
    PAO       = 'pao'
    LIVRO     = 'livro'
    CASTELO   = 'castelo'
    ESPADA    = 'espada'
    RAPIDAMENTE    = 'rapidamente'
    LENTAMENTE     = 'lentamente'
    SILENCIOSAMENTE = 'silenciosamente'
    E         = 'e'
    DEPOIS    = 'depois'

    # Lista para o Lexer consultar
    KEYS = [
        GATO, MENINO, DRAGAO, CAVALEIRO,
        COMEU, ACHOU, DERRUBOU, SEGUROU,
        PAO, LIVRO, CASTELO, ESPADA,
        RAPIDAMENTE, LENTAMENTE, SILENCIOSAMENTE,
        E, DEPOIS
    ]