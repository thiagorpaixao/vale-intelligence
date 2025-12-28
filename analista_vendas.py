import pandas as pd
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# 1. Carregar chave e configurar IA
load_dotenv()
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

# 2. Dados reais de um Distribuidor Schneider (Vale Automação)
# Cenário: Mix de produtos de curva A e curva C
dados = {
    'Familia_Produto': [
        'Inv. Altivar ATV320', 
        'CLP Modicon M221', 
        'IHM Harmony GTO', 
        'Disjuntor Motor TeSys', 
        'Sensor Telemecanique'
    ],
    'Estoque_Atual': [5, 40, 2, 150, 300],
    'Vendas_Mes_Atual': [2, 12, 0, 80, 15],
    'Meta_Vendas': [8, 30, 4, 100, 50],
    'Margem_Lucro_%': [12, 18, 25, 15, 30]
}

df = pd.DataFrame(dados)

# 3. Engenharia de Dados (Cálculos de performance)
df['Atingimento_%'] = (df['Vendas_Mes_Atual'] / df['Meta_Vendas']) * 100
df['Giro_Estoque'] = df['Vendas_Mes_Atual'] / df['Estoque_Atual']

# 4. Transformar em texto para o Consultor IA ler
dados_txt = df.to_string(index=False)

# 5. Prompt Especialista Schneider
prompt = f"""
Você é o Diretor Comercial da Vale Automação, especialista exclusivo Schneider Electric.
Analise a performance de vendas abaixo:

{dados_txt}

CONTEXTO:
- O Altivar (ATV) e Modicon são carros-chefe.
- A IHM Harmony tem margem alta, mas não vendeu nada (Risco).
- Sensores têm estoque parado.

TAREFAS:
1. Aponte o maior problema de "Dinheiro Parado" no estoque.
2. Sugira uma campanha de "Cross-Selling" (Venda Cruzada) usando a linha TeSys (que vende bem) para puxar outro produto.
3. Escreva um argumento de vendas curto para os vendedores focarem na IHM Harmony.

Responda como um executivo experiente.
"""

print("--- CONSULTOR SCHNEIDER EM AÇÃO ---")
resposta = llm.invoke(prompt)
print(resposta.content)