import pandas as pd

# 1. Dados fictícios
dados = {
    'Produto': ['Inversor WEG', 'CLP Siemens', 'Sensor Indutivo', 'Inversor WEG'],
    'Quantidade': [5, 2, 50, 3],
    'Preco_Unitario': [1500, 3000, 200, 1500]
}

# 2. Criando Tabela
df = pd.read_json(pd.DataFrame(dados).to_json())

# 3. Calculando
df['Total_Venda'] = df['Quantidade'] * df['Preco_Unitario']
faturamento = df['Total_Venda'].sum()

print("--- SUCESSO ---")
print(f"Faturamento Total: R$ {faturamento:,.2f}")