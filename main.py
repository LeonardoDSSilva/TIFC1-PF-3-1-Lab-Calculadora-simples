print("=== CALCULADORA ===")
while True:
    print("1 - Adição")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")
    opcao = input("Escolha uma operação: ")

    if opcao in ['1', '2', '3', '4']:
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))

        if opcao == '1':
            resultado = num1 + num2
            print(f"Resultado: {resultado}")
        elif opcao == '2':
            resultado = num1 - num2
            print(f"Resultado: {resultado}")
        elif opcao == '3':
            resultado = num1 * num2
            print(f"Resultado: {resultado}")
        elif opcao == '4':
            if num2 != 0:
                resultado = num1 / num2
                print(f"Resultado: {resultado}")
            else:
                print("Não é possível dividir por zero.")
    else:
        print("Operação inválida.")
    parada_input = input("Deseja realizar outra operação? (s/n): ")
    if parada_input.lower() != 's':
        break
