from inversao_string import inverter_string
from verificacao_parenteses import parenteses_balanceados

def executar_inversao_string():
    palavra = input("Entrada:\n").strip()
    print("Saida Esperada:")
    print("Palavra invertida: ", inverter_string(palavra))

    print("*"*30)

def executar_verificacao_parenteses():
    testes = ["((A+B) * C)", "(A+B))", "((A+B)", "((A+B) * (C-D))", "(A))+(B*C)"]

    print("*"*30)

    print("\nTeste:")
    for exp in testes:
        resultado = "Valido" if parenteses_balanceados(exp) else "Invalido"
        print(f"{exp} -> {resultado}")


if __name__ == "__main__":
    executar_inversao_string()
    executar_verificacao_parenteses()
