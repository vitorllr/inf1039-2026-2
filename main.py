print("Bicalho e o melhor prof do mundo")


def calcula_imc(peso, altura):
    return peso/(altura**2)

altura = int(input("Digite a altura: "))

peso = int(input("Digite o peso: "))

imc = calcula_imc(peso, altura)
print(f"O seu IMC é {imc}")

if imc > 30:
    print("Voce esta fora do peso para sua altura")

if imc < 17:
    print("Vai comer maluco!!!")

