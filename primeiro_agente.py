import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# 1. Carregar a chave do cofre (.env)
load_dotenv()

# 2. Configurar o Cérebro (usando o modelo gpt-4o-mini que é barato e rápido)
# Se você tiver acesso ao gpt-4, pode mudar ali.
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

# 3. O Prompt (A Pergunta)
pergunta = "Sou diretor comercial de automação. Me dê 3 dicas curtas para motivar minha equipe numa segunda-feira."

print("--- PENSANDO... ---")

# 4. A Mágica
resposta = llm.invoke(pergunta)

print(resposta.content)
print("-------------------")