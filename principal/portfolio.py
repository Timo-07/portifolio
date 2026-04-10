# -*- coding: utf-8 -*-
"""
Created on Fri Nov 21 06:11:21 2025

@author: Timo Gandalo
"""

import streamlit as st
import os

def ft_portfolio():
    st.title('Portfolio')
    col1, col2 = st.columns(2)
    
    with col1:
        with st.expander("Experiência"):
            st.write(""" 
                     
                     - +4 Anos de experiência em programação
                     - Criar modelo especializado de predicao
                     
                     """)
    with col2:
        with st.expander("Educação"):
            st.write(""" 
                     - Técnico médio de sistemas informático
                     - Licenciado em Engenharia Informática
                     - Certificacao em Machine Learning
                     
                     """)
    co1, co2, co3 = st.columns((1,2,1))
    with co2:
        
        with st.expander("Meus Projectos Favoritos"):
            st.write(""" 
                     - Construção de um sistema de reclamação assuntos acadêmicos
                     - Xikila envio e recebimento de dinheiro
                     - Gestão de desempenho profissional com AI 
                     
                     """)
            col1, col2, col3 = st.columns((1,2,1))
            with col2:
                base_dir = os.path.dirname(__file__)
                cv = os.path.join(base_dir, 'imagem', 'curriculum.pdf')
                if os.path.exists(cv):
                    with open(cv, "rb") as file:
                        
                        st.download_button( label= "Download CV", data = file, file_name="curriculum.pdf")
                else:
                    st.write("Adquira o meu CV fora")