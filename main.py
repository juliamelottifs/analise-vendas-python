# Lista de vendas
vendas = [
    {"produto": "Mouse", "quantidade": 2, "preco": 50},
    {"produto": "Teclado", "quantidade": 1, "preco": 120},
    {"produto": "Headset", "quantidade": 1, "preco": 200},
    {"produto": "Notebook", "quantidade": 1, "preco": 3000}
]

# Faturamento total
faturamento_total = 0

for venda in vendas:
    faturamento_total += venda["quantidade"] * venda["preco"]

print("💰 Faturamento total:", faturamento_total)

# Produto mais vendido
mais_vendido = ""
maior_qtd = 0

for venda in vendas:
    if venda["quantidade"] > maior_qtd:
        maior_qtd = venda["quantidade"]
        mais_vendido = venda["produto"]

print("🔥 Produto mais vendido:", mais_vendido)

# Relatório
print("\n📊 Relatório de vendas:")
for venda in vendas:
    print(f"{venda['produto']} - {venda['quantidade']} unidades - R$ {venda['preco']}")