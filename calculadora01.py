def soma(a,b):
  return a + b

def subtracao(a,b):
  return a - b

def multiplicacao(a,b):
  return a * b

def divisao(a,b):
  if b == 0:
     raise ZeroDivisionError("Divisão por zero não é permitida")
  return a // b

operacoes_validas = {
     '+' : soma,
     '-' : subtracao,
     '*' : multiplicacao,
     '/' : divisao,
}

def pedir_numero(prompt):
   while True:
       try:
           return int(input(prompt))
       except ValueError:
           print("Entrada inválida. Por favor, digite um número inteiro.")

def main():
    while True:
        operacao = input("Digite a operação que deseja realizar (+, -, *, /) ou 'sair' para encerrar: ").strip()
        if operacao.lower() == 'sair':
           print("Encerrando o programa.")
           break

        if operacao not in operacoes_validas:
           print("Operação inválida. Tente novamente.")
           continue

        numero_1 = pedir_numero("Digite um número: ")
        numero_2 = pedir_numero("Digite um segundo número: ")

        try:
            resultado = operacoes_validas[operacao](numero_1, numero_2)
        except ZeroDivisionError as e:
            print(f"Erro: {e}")
            continue
        print(f"Resultado de {numero_1} {operacao} {numero_2} = {resultado}")

if __name__ == "__main__":
    main()
