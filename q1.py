# Lê um número inteiro do usuário
valor_limite = int(input("Digite um valor inteiro: "))

# Variáveis para armazenar os números como texto
numeros_pares = ""
numeros_impares = ""

# Loop para verificar cada número de 1 até o valor_limite
for numero in range(1, valor_limite + 1):
    # Se o resto da divisão por 2 for 0, é par
    if numero % 2 == 0:
        numeros_pares = numeros_pares + str(numero) + ", "
    # Caso contrário, é ímpar
    else:
        numeros_impares = numeros_impares + str(numero) + ", "

# Exibe o resultado final
print("Números pares até " + str(valor_limite) + ": " + numeros_pares)
print("Números ímpares até " + str(valor_limite) + ": " + numeros_impares)