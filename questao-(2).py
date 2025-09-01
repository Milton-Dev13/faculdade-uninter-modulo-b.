# Bem-vindo à Bodega do Milton - versão arretada do código 😄
print("Ôxe! Seja bem-vindo à Bodega do Milton Vieira 🤠")

# Função que calcula os juros baseado na quantidade de parcelas
def calcular_juros(vezes):
    if vezes < 4:
        return 0.0
    elif 4 <= vezes < 6:
        return 0.04
    elif 6 <= vezes < 9:
        return 0.08
    elif 9 <= vezes < 13:
        return 0.16
    else:
        return 0.32

# Função que faz os cálculos do parcelamento
def calcular_parcelamento(valor, vezes):
    juros = calcular_juros(vezes)
    parcela = (valor * (1 + juros)) / vezes
    total = parcela * vezes
    return parcela, total, juros

# Função principal do sistema
def main():
    try:
        # Pedindo o valor da compra
        valor = float(input("Diz aí, cabra... Qual o valor da compra? R$ "))
        # Perguntando em quantas vezes vai querer dividir
        vezes = int(input("Vai querer dividir em quantas vezes, hein? "))

        # Checando se o número de parcelas é válido
        if vezes < 1:
            print("Eita! Tem que ser pelo menos 1 parcela, viu?")
            return

        # Chamando a função pra calcular tudo
        parcela, total, juros = calcular_parcelamento(valor, vezes)

        # Mostrando o resultado final
        print("\n--- Resumo da venda na Bodega do Milton vieira ---")
        print(f"Juros: {juros * 100:.0f}%")
        print(f"{vezes}x de R$ {parcela:.2f}")
        print(f"Total a pagar: R$ {total:.2f}")

    except ValueError:
        print("Eita! Tu digitou alguma coisa errada aí... Só pode número, viu?")

# Chamando a função principal
main()
