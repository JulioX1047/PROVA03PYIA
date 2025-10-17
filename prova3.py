produtos = {}

for i in range(5):
    nome = input("Digite o nome do produto: ")
    while True:
        try:
            preco = float(input(f"Digite o preço de {nome}: "))
            break
        except ValueError:
            print("Preço inválido. Digite um número.")
    produtos[nome] = preco

total = sum(produtos.values())
print(f"Valor total da compra: R$ {total:.2f}")
