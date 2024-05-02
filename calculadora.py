def soma(a, b):
    return a + b

def subtracao(a, b):
    return a - b

def multiplicacao(a, b):
    return a * b

def divisao(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Erro! Divisão por zero não é permitida."

def exponenciacao(a, b):
    return a ** b

def raiz_quadrada(a):
    if a >= 0:
        return a ** 0.5
    else:
        return "Erro! Não é possível calcular a raiz quadrada de um número negativo."

def calculadora():
    while True:
        print("\nSelecione a operação desejada:")
        print("1. Soma")
        print("2. Subtração")
        print("3. Multiplicação")
        print("4. Divisão")
        print("5. Exponenciação")
        print("6. Raiz Quadrada")
        print("7. Sair")

        escolha = input("Digite o número da operação desejada: ")

        if escolha in ('1', '2', '3', '4', '5'):
            num1 = float(input("Digite o primeiro número: "))
            num2 = float(input("Digite o segundo número: "))

            if escolha == '1':
                print("Resultado:", soma(num1, num2))
            elif escolha == '2':
                print("Resultado:", subtracao(num1, num2))
            elif escolha == '3':
                print("Resultado:", multiplicacao(num1, num2))
            elif escolha == '4':
                print("Resultado:", divisao(num1, num2))
            elif escolha == '5':
                print("Resultado:", exponenciacao(num1, num2))
        elif escolha == '6':
            num = float(input("Digite o número para calcular a raiz quadrada: "))
            print("Resultado:", raiz_quadrada(num))
        elif escolha == '7':
            print("Encerrando a calculadora.")
            break
        else:
            print("Escolha inválida. Por favor, escolha uma opção válida.")

calculadora()

