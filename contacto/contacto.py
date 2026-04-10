# -*- coding: utf-8 -*-
"""
Created on Fri Nov 21 06:12:30 2025

@author: Timo Gandalo
"""

import streamlit as st

def ft_contacto():
    st.title("Contactar-me")
    
    with st.form(key='contact_form'):
        nome = st.text_input("Nome")
        email = st.text_input("Email")
        mensagem = st.text_area("Mensagem")
        btn_submeter = st.form_submit_button('Enviar')
        
        if btn_submeter:
            if len(nome) < 2:
                st.warning('Nome muito curto.')
            elif '@' not in email:
                st.warning("Email invalido")
            else:
                st.success('Obrigado por enviar sua mensagem!')
    col1, col2, col3, col4, col5 = st.columns(5)
    with col3:
        
        st.markdown("[LinkedIn](https://www.linkedin.com/in/timo)[|GitHub|](https://www.twitter.com/timo)[Twitter](https://www.facabook.com)[|Facebook](https:www.instagram.com/)")