import streamlit as st

@st.dialog("Deletar dados do aluno")
def modal_editar(id_aluno):
    st.write (id_aluno)