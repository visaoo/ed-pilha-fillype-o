from pilha import Stack


def parenteses_balanceados(expressao):
    pilha = Stack()

    for caractere in expressao:
        if caractere == "(":
            pilha.push(caractere)
        elif caractere == ")":
            if pilha.is_empty():
                return False
            pilha.pop()

    return pilha.is_empty()