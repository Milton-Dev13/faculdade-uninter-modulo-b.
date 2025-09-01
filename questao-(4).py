# Fábrica de Camisas do Milton Vieira de Jesus

print("E aí meu povo! Bem-vindos à Fábrica de Camisas do Milton Vieira de Jesus 😎")
print("Aqui o negócio é sério, mas a conversa é de boa. Bora fazer esse pedido!")
print("-----------------------------------------------")

# Escolhe o modelo e dá o valor de acordo
def escolher_modelo():
    while True:
        print("\nModelos disponíveis, visse?")
        print("MCS - Manga Curta Simples (R$1,80)")
        print("MLS - Manga Longa Simples (R$2,10)")
        print("MCE - Manga Curta com Estampa (R$2,90)")
        print("MLE - Manga Longa com Estampa (R$3,20)")
        tipo = input("Qual modelo tu vai querer, hein? ").strip().upper()

        if tipo == "MCS":
            return 1.80
        elif tipo == "MLS":
            return 2.10
        elif tipo == "MCE":
            return 2.90
        elif tipo == "MLE":
            return 3.20
        else:
            print("Oxente, esse modelo nem existe! Tenta de novo aí.")

# Pega a quantidade e já aplica o desconto
def pegar_qtd():
    while True:
        try:
            qtd_original = int(input("Me diga aí quantas camisas tu vai levar: "))
            if qtd_original > 20000:
                print("Eita, é camisa demais! A gente num dá conta disso tudo não...")
                continue
            elif qtd_original < 20:
                return qtd_original, qtd_original
            elif 20 <= qtd_original < 200:
                return qtd_original, qtd_original * 0.95  # 5% de desconto
            elif 200 <= qtd_original < 2000:
                return qtd_original, qtd_original * 0.93  # 7% de desconto
            else:
                return qtd_original, qtd_original * 0.88  # 12% de desconto
        except ValueError:
            print("Num faz isso não... digita um número direito aí, visse?")

# Escolhe o tipo de frete
def escolher_frete():
    while True:
        print("\nE como tu vai querer receber o pedido?")
        print("0 - Vem buscar aqui na fábrica (de grátis!)")
        print("1 - Transportadora (+ R$100)")
        print("2 - Sedex (+ R$200)")
        frete = input("Escolhe aí (0, 1 ou 2): ").strip()

        if frete == "0":
            return 0
        elif frete == "1":
            return 100
        elif frete == "2":
            return 200
        else:
            print("Vixe... opção errada. Tenta outra vez, cabra!")

# Agora vamo fechar a conta, né?
def main():
    print("\n--- Bora calcular isso aí ---")

    preco_unitario = escolher_modelo()
    qtd_original, qtd_descontada = pegar_qtd()
    valor_frete = escolher_frete()

    total = (preco_unitario * qtd_descontada) + valor_frete

    print("\n--- RESUMO DO PEDIDO ---")
    print(f"TOTAL: R$ {total:.2f} (MODELO: R$ {preco_unitario:.2f} * QUANTIDADE (COM DESCONTO): {qtd_descontada:.0f} + FRETE: R$ {valor_frete:.2f})")
    print("Valeu mesmo! A Fábrica do Milton agradece, volte sempre! 🙌")

# Chama o programa
main()
