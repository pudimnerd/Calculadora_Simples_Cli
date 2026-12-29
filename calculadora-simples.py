print("===Calculadora Simples===\n")

n1 = float(input("Digite o primeiro número: "))
n2 = float(input("Digite o segundo número: "))

def escolher_operacao() -> str:
    opcoes = {
        "1": "+",
        "2": "-",
        "3": "*",
        "4": "/",
    }
print("\nEscolha uma operação: ")
print("1) Adicão (+)")
print("2) Subtracão (-)")
print("3) Multiplicação (*)")
print("4) Divisão (/)")
print("0) Sair")
operacao = input("\nDigite aqui: ")

if operacao == "0":
    print("Saindo...")
    raise SystemExit

n1 = float(input("Digite o primeiro número: "))
n2 = float(input("Digite o segundo número: "))
res = None

if operacao == "1":
   res = n1 + n2
elif operacao == "2":
   res = n1 - n2
elif operacao == "3":
   res = n1 * n2
elif operacao == "4":
   res = n1 / n2
print(f"O resultado é igual a {res}")
