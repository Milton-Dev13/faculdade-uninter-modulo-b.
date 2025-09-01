# Bodega do Milton te dá um cheiro e te recebe arretado!
print("Oi, seu cabra! Aqui é a Bodega do Milton, vamo que vamo! 😄")
print("Quem tá falando é Milton Vieira de Jesus, direto de Alagoas!")
print("\n--- Cardápio de Marmita da Bodega ---")
print("Tem Bife Acebolado (BA) e Filé de Frango (FF)")
print("Tamanhos e preços, fique ligado visse!:")
print("P (Pequeno): BA R$16,00 | FF R$15,00")
print("M (Médio):   BA R$18,00 | FF R$17,00")
print("G (Grande):  BA R$22,00 | FF R$21,00")
print("----------------------------\n")

def main():
    total_da_bodega = 0  # É aqui que a gente vai juntando o valor da conta

    while True:
        sabor = input("Me diga aí o sabor que tu quer (BA pra Bife, FF pro Frango): ").strip().upper()
        if sabor not in ['BA', 'FF']:
            print("Oxente, esse sabor não tem não! Tenta de novo.")
            continue  # Volta pra pedir o sabor

        tamanho = input("Agora me diz o tamanho (P, M ou G): ").strip().upper()
        if tamanho not in ['P', 'M', 'G']:
            print("Eita, tamanho errado! Tenta de novo, visse?")
            continue  # Volta pra pedir tamanho

        # Descobre o preço conforme o pedido
        if sabor == 'BA':
            if tamanho == 'P':
                preco = 16
            elif tamanho == 'M':
                preco = 18
            else:
                preco = 22
        else:  # Frango
            if tamanho == 'P':
                preco = 15
            elif tamanho == 'M':
                preco = 17
            else:
                preco = 21

        total_da_bodega += preco

        print(f"Beleza, tu escolheu {sabor} tamanho {tamanho}, vai custar R$ {preco:.2f}")

        mais_pedido = input("Quer pedir mais alguma coisa? (sim/nao): ").strip().lower()
        if mais_pedido == 'sim':
            continue  # Segue o baile
        else:
            break  # Hora de fechar a conta

    print(f"\nO total da tua compra aqui na Bodega do Milton é: R$ {total_da_bodega:.2f}")
    print("Valeu por comprar com a gente visse, volte sempre, cabra!")

main()
