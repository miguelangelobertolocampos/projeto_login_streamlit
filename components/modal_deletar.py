import streamlit as st
from controllers.alunos_controllers import deletar_aluno
import time

@st.dialog("Deletar dados do aluno")
def modal_deletar(id_aluno, nome_aluno):
    st.subheader(f"""Você deseja deletar o aluno {nome_aluno}? 
                 Se sim, clique em "Deletar" 
                 Se não, clique em "Cancelar" """)
    
    colunas = st.columns(2)

    with colunas[0]:
        btn_deletar = st.button("Deletar", use_container_width=True)

    with colunas[1]:
        btn_cancelar = st.button("Cancelar", use_container_width=True)

    if btn_deletar:
        result_deletar = deletar_aluno(id_aluno)
        
        if result_deletar:
            st.success("Aluno deletado com sucesso!")
            time.sleep(1)
            st.rerun()
        else:
            st.error("Não foi possível deletar o aluno!")

    if btn_cancelar:
        st.rerun()