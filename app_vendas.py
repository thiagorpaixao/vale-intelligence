import streamlit as st
import pandas as pd
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import base64
from io import StringIO
import os

# --- 1. CONFIGURAÇÃO GERAL ---
load_dotenv()
st.set_page_config(page_title="Vale AI | Sistema IAD", page_icon="⚡", layout="wide")

# --- 2. DESIGN SYSTEM ---
def set_design_system(bg_image_file):
    if os.path.exists(bg_image_file):
        with open(bg_image_file, "rb") as f:
            data = f.read()
        bin_str = base64.b64encode(data).decode()
        bg_css = f"""
            <style>
            .stApp {{
                background-image: url("data:image/png;base64,{bin_str}");
                background-size: cover;
                background-position: center;
                background-attachment: fixed;
            }}
            </style>
        """
        st.markdown(bg_css, unsafe_allow_html=True)
    
    st.markdown("""
        <style>
        .block-container {
            background-color: rgba(14, 17, 23, 0.95);
            border-radius: 15px; padding: 3rem; margin-top: 2rem;
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255, 255, 255, 0.1);
        }
        h1, h2, h3 { color: #ffffff !important; font-family: 'Helvetica Neue', sans-serif; }
        p, li, div { color: #e0e0e0; }
        .stButton>button {
            background-color: #3DCD58 !important; color: #000000 !important;
            font-weight: bold; border-radius: 8px; border: none; transition: all 0.3s ease;
        }
        [data-testid="column"]:nth-of-type(2) [data-testid="stImage"] img {
            filter: drop-shadow(0 0 8px rgba(61, 205, 88, 0.6));
        }
        </style>
    """, unsafe_allow_html=True)

set_design_system('fundo_tech.jpg')

# --- 3. INTELIGÊNCIA ARTIFICIAL (COM TRAVA DE OBSOLESCÊNCIA) ---

def processar_imagem(uploaded_file):
    bytes_data = uploaded_file.getvalue()
    base64_image = base64.b64encode(bytes_data).decode('utf-8')
    llm = ChatOpenAI(model="gpt-4o", temperature=0)
    messages = [{"role": "user", "content": [
        {"type": "text", "text": "Analise esta imagem técnica. Extraia TODOS os códigos e especificações. Retorne texto puro."},
        {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"}}
    ]}]
    return llm.invoke(messages).content

def agente_chat(entrada):
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0) # Temperatura 0 para ser rígido
    prompt = f"""
    Você é um Engenheiro Sênior da Vale Automação, Especialista Schneider.
    PERGUNTA: "{entrada}"
    
    MISSÃO: Converter para Schneider (Premium vs Combate).
    
    🚨 REGRA CRÍTICA DE OBSOLESCÊNCIA (LEIA COM ATENÇÃO):
    1. Você está PROIBIDO de sugerir produtos fora de linha (Obsoletos/Descontinuados).
    2. Se a entrada for um produto antigo (ex: Altivar 312, ATV61, ATV71, Twido, Zelio Logic antigo, Magelis XBT), SUGIRA A MIGRAÇÃO para a linha atual.
    3. LISTA DE SUBSTITUIÇÃO OBRIGATÓRIA:
       - Twido -> Modicon M221
       - ATV12/312 -> ATV320
       - ATV61/71 -> ATV600 ou ATV900
       - Magelis -> Harmony GTO/ST6
       - TeSys D antigo -> TeSys Deca (Mesmo PN, mas cite a linha nova)
    
    ESTRUTURA DA RESPOSTA (Markdown):
    
    ### 🎯 Análise Técnica
    *Identifique o produto.*
    
    ---
    ### 💎 Opção PREMIUM (Linha Atual: [Nome])
    **Código:** `[Part Number]`
    ✅ **Status:** Produto Ativo (Comercializado)
    🔗 [Link Datasheet](https://www.se.com/br/pt/product/[Part Number])
    
    ### 🛡️ Opção COMBATE (Linha Atual: [Nome])
    **Código:** `[Part Number]`
    ✅ **Status:** Produto Ativo (Comercializado)
    ⚠️ **Diferença:** [Explique o trade-off]
    🔗 [Link Datasheet](https://www.se.com/br/pt/product/[Part Number])
    """
    return llm.invoke(prompt).content

def agente_bulk(texto_entrada):
    llm = ChatOpenAI(model="gpt-4o", temperature=0)
    
    prompt = f"""
    Você é o Motor de Conversão da Vale Automação.
    
    ENTRADA:
    {texto_entrada}
    
    REGRAS DE OURO (CYCLE LIFE):
    1. GARANTA que o part-number sugerido é da linha ATUAL (Comercializada em 2025).
    2. NUNCA sugira itens obsoletos (Ex: Não use ATV312, use ATV320. Não use ATV61, use ATV600).
    3. Se a entrada for um item antigo da própria Schneider, faça a MIGRAÇÃO para o novo.
    
    SAÍDA (CSV separado por ponto e vírgula ;):
    Ref_Entrada;Especificacao;Ref_Schneider_Premium;Status_Ciclo_Vida;Ref_Schneider_Combate;Diferenca_Combate;Link_Datasheet
    
    Coluna 'Status_Ciclo_Vida': Deve estar sempre escrito "ATIVO/COMERCIALIZADO". Se tiver dúvida, escreva "VERIFICAR DISPONIBILIDADE".
    
    Retorne apenas o CSV.
    """
    return llm.invoke(prompt).content

# --- 4. INTERFACE ---

c1, c2 = st.columns([0.80, 0.20])
with c1:
    st.title("VALE INTELLIGENCE")
    st.markdown("##### Automação Industrial | Distribuidor Schneider Electric")
with c2:
    if os.path.exists("logo_vale_branco.png"):
        st.image("logo_vale_branco.png", use_container_width=True)

st.markdown("---")

aba1, aba2 = st.tabs(["🚀 CONSULTA RÁPIDA", "📂 CONVERSÃO EM MASSA"])

with aba1:
    st.markdown("### Assistente Consultivo (Filtro Ativo)")
    st.caption("Filtro de Obsolescência Ligado: O sistema priorizará apenas linhas modernas (ATV320/600/900, M2xx, TeSys Deca).")
    msg = st.chat_input("Ex: Preciso substituir um inversor ATV312 de 2cv...")
    if msg:
        with st.chat_message("user"): st.write(msg)
        with st.chat_message("assistant", avatar="⚡"):
            with st.spinner("Verificando ciclo de vida e convertendo..."):
                st.markdown(agente_chat(msg))

with aba2:
    st.markdown("### Upload de Arquivos (Com Validação de Ciclo de Vida)")
    uploaded = st.file_uploader("", type=["png", "jpg", "jpeg", "xlsx", "csv"])
    
    if uploaded:
        st.info("Arquivo recebido. Validando itens em linha...")
        texto = ""
        try:
            if uploaded.type in ["image/png", "image/jpeg", "image/jpg"]:
                with st.spinner("Lendo imagem..."):
                    texto = processar_imagem(uploaded)
            else:
                df = pd.read_excel(uploaded) if "sheet" in uploaded.type else pd.read_csv(uploaded)
                texto = df.to_string()
            
            if texto:
                with st.spinner("Convertendo e filtrando obsoletos..."):
                    csv_res = agente_bulk(texto)
                
                csv_clean = csv_res.replace("```csv", "").replace("```", "").strip()
                try:
                    df_final = pd.read_csv(StringIO(csv_clean), sep=";")
                    st.success("Tabela Gerada (Apenas Itens Ativos)")
                    st.dataframe(df_final, use_container_width=True)
                    st.download_button("📥 Baixar Planilha (.csv)", csv_clean, "conversao_modernizada.csv", "text/csv", type="primary")
                except:
                    st.text(csv_res)
        except Exception as e:
            st.error(f"Erro: {e}")