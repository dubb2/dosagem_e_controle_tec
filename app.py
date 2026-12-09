"""Página inicial - Concreto: dosagem e controle."""
import os
import streamlit as st

st.set_page_config(page_title="Concreto: dosagem e controle", page_icon="🧱")
st.title("🧱 Concreto: dosagem e controle")
st.caption("Projeto didático · MCC I · UFMT")

st.markdown("""
Dois módulos que fecham o ciclo do concreto estrutural:

1. **Dosagem (IPT/EPUSP):** a partir de três traços de laboratório, ajusta as leis
   de Abrams, Lyse e Molinari e calcula o traço para o fck de projeto.
2. **Controle (NBR 12655:2022):** calcula o fck,est dos lotes e decide aceitar
   ou abrir não conformidade.

Use o menu lateral. O fck e a condição de preparo definidos na dosagem são
repassados ao controle.
""")
proj = st.session_state.get("projeto")
if proj:
    st.info(f"Projeto atual: fck = {proj['fck']:g} MPa · condição {proj['condicao']}")
for arq, rotulo, icone in [("pages/1_Dosagem.py", "Ir para Dosagem", "🧪"),
                           ("pages/2_Controle.py", "Ir para Controle", "✅")]:
    if os.path.exists(os.path.join(os.path.dirname(__file__), arq)):
        st.page_link(arq, label=rotulo, icon=icone)
    else:
        st.error(f"Arquivo não encontrado no repositório: `{arq}`. "
                 "Confira se a pasta `pages/` existe e se o nome é exatamente esse.")
st.warning("Ferramenta educacional: confira normas e valores antes de uso profissional.")
