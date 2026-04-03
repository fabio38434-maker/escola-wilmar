import streamlit as st
import pandas as pd
import hashlib

# Configurações básicas
st.set_page_config(page_title="Escola Wilmar Cava Barros", layout="wide")

# Identificação
st.sidebar.title("🏫 Gestão 2026")
st.sidebar.info("Escola: Mun. Wilmar Cava Barros\n\nDiretora: Denise Crespo\n\nPedagoga: Mara\n\nDesenvolvedor: Fábio Viana")

# Função de cores automáticas
def gerar_cor(nome):
    if not nome or "---" in nome: return ""
    hash_n = hashlib.md5(nome.encode()).hexdigest()
    r = int(hash_n[:2], 16) % 128 + 127
    g = int(hash_n[2:4], 16) % 128 + 127
    b = int(hash_n[4:6], 16) % 128 + 127
    return f'background-color: rgb({r}, {g}, {b}); color: black; font-weight: bold;'

def estilo(val):
    if " - " in str(val):
        prof = val.split(" - ")[1]
        return gerar_cor(prof)
    return ""

# Título e Abas
st.title("📅 Sistema de Horários e Frequência")
tab1, tab2 = st.tabs(["Horários EF2", "Mapa de Merenda"])

with tab1:
    st.subheader("Quadro de Horários 2026")
    turma = st.selectbox("Selecione a Turma", ["601", "602", "603", "701", "702", "801", "802", "901", "EJA"])
    
    # Dados de exemplo (Alimentação manual aqui por enquanto)
    dados = {
        "Horário": ["07:00", "08:00", "09:00", "10:00", "11:00", "12:00"],
        "Segunda": ["HIS - LARA", "HIS - LARA", "POR - ADAILMA", "POR - ADAILMA", "MAT - ANDREA", "MAT - ANDREA"],
        "Terça": ["GEO - WESLEY", "GEO - WESLEY", "CIE - BIANCA", "CIE - BIANCA", "MAT - ANDREA", "---"]
    }
    df = pd.DataFrame(dados)
    st.table(df.style.applymap(estilo))

with tab2:
    st.subheader("🍲 Contagem Diária de Merenda")
    m_alunos = st.number_input("Alunos Manhã", value=0)
    t_alunos = st.number_input("Alunos Tarde", value=0)
    st.metric("Total Geral", m_alunos + t_alunos)
    if st.button("Salvar Registro"):
        st.success("Dados registrados com sucesso!")
