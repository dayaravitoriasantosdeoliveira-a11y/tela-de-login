import streamlit as st

st.title("acesso ao sistema")

usuario = st.text_input("digite seu usuario")
senha = st.text_input("digite sua senha", type="password")

if st.button("entrar no sistema"):
    if usuario == "admin" and senha == "1234":
        st.success("parebéns! você entrou.")
    else:
        st.error("usuario ou senha incorreta.")    