from pilha import Stack


def inverter_string(texto):
    pilha = Stack()

    for caractere in texto:
        pilha.push(caractere)

    resultado = []
    while not pilha.is_empty():
        resultado.append(pilha.pop())

    return "".join(resultado)