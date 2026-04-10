# -*- coding: utf-8 -*-
"""
Created on Fri Nov 21 06:05:09 2025

@author: Timo Gandalo
"""

import streamlit as st
import os

from portfolio import ft_portfolio
from contacto import ft_contacto


def ft_home():
    col1, col2, col3, col4 = st.columns((1,1,1,1))
    with col2:
        st.title("OLÁ  !")
        st.header("Eu sou o Timóteo Gandalo")
        st.write(""" 
                 Eu sou um programador apaixonado por algoritmos e analise de dados.
                 
                 Eu tenho uma experiência consideravel em programação web, fintech, machine learning e mobile. Já trabalhei em vários projecos ligados area de mineração de textos e sistemas integradod.
                 
                Eu acredito todo aprendizado pode mudar o mundo """)
        st.write(""" - **Minhas Habilidades**
                 
    - Desenvolvimento de software
    - Criação de modelos de AI
    - Exploração de dados
    - Desenvovimento de Fintech
    - Business Intelligence
                 
                 
  - **Eu gosto de**
  
      - Musica
      - Ler
      - Filme
      - Footbol """)
        st.markdown("[LinkedIn](https://www.linkedin.com/in/timo)[|GitHub|](https://www.twitter.com/timo)[Twitter](https://www.facabook.com)[|Facebook](https:www.instagram.com/)")
        
    with col3:
        base_dir = os.path.dirname(__file__)
        imagem = os.path.join(base_dir, 'imagem', 'timo.jpg')
        st.image(imagem, width=500)
st.set_page_config(page_title='Timóteo Gandalo -Portfolio', layout='wide' )

if __name__ == "__main__":
    tab1, tab2, tab3 = st.tabs(["Home", "Portfolio", "Contacto"])
    with tab1:
        ft_home()
    with tab2:
        ft_portfolio()
    with tab3:
        ft_contacto()
